from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer
from .ai_module import generate_ai_response, summarize_conversation
from .embeddings_index import EmbeddingsIndex
from django.utils import timezone
from django.shortcuts import get_object_or_404

class ConversationViewSet(viewsets.ModelViewSet):
    queryset = Conversation.objects.all().order_by('-start_time')
    serializer_class = ConversationSerializer

    @action(detail=True, methods=['post'])
    def end(self, request, pk=None):
        convo = self.get_object()
        convo.end_time = timezone.now()
        convo.status = 'ended'
        convo.duration_seconds = int((convo.end_time - convo.start_time).total_seconds())
        convo.summary = summarize_conversation(convo.id)
        convo.save()
        return Response({'summary': convo.summary})

    @action(detail=False, methods=['get'])
    def search_semantic(self, request):
        q = request.query_params.get('q', '')
        if not q:
            return Response({'results': []})
        idx = EmbeddingsIndex()
        results = idx.search(q, top_k=5)
        return Response({'results': results})

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all().order_by('timestamp')
    serializer_class = MessageSerializer

    def create(self, request, *args, **kwargs):
        data = request.data
        convo = get_object_or_404(Conversation, id=data['conversation'])
        message = Message.objects.create(conversation=convo, sender=data.get('sender','user'), content=data['content'])
        if message.sender == 'user':
            ai_text = generate_ai_response(convo, message.content)
            ai_msg = Message.objects.create(conversation=convo, sender='ai', content=ai_text)
            # add to embeddings index
            idx = EmbeddingsIndex()
            idx.add_item({'text': message.content, 'conversation_id': convo.id, 'message_id': message.id})
            idx.add_item({'text': ai_text, 'conversation_id': convo.id, 'message_id': ai_msg.id})
            return Response({'ai_response': ai_text, 'ai_message_id': ai_msg.id}, status=status.HTTP_201_CREATED)
        return Response(MessageSerializer(message).data, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def ai_query(request):
    q = request.data.get('query', '')
    context = request.data.get('context', [])
    context_text = "\n\n".join([c.get('text','') for c in context[:6]])
    full_prompt = f"You are a conversation assistant. Use the following excerpts from previous conversations to answer the user's question.\n\nContext:\n{context_text}\n\nQuestion: {q}\nAnswer concisely and mention which excerpts you used."
    from .ai_module import call_openai_chat, call_local_llm, USE_LOCAL_LLM, LMSTUDIO_URL
    if USE_LOCAL_LLM and LMSTUDIO_URL:
        ans = call_local_llm(full_prompt)
    else:
        ans = call_openai_chat(full_prompt, messages=[])
    return Response({'answer': ans})
