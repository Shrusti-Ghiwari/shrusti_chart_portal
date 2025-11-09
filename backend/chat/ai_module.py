import os
from .models import Conversation, Message

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4o-mini')
USE_LOCAL_LLM = os.getenv('USE_LOCAL_LLM', 'false').lower() == 'true'
LMSTUDIO_URL = os.getenv('LMSTUDIO_URL')

def call_openai_chat(prompt, messages=None):
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        chat_messages = messages or []
        chat_messages = chat_messages + [{'role':'user','content':prompt}]
        resp = openai.ChatCompletion.create(
            model=OPENAI_MODEL,
            messages=chat_messages,
            max_tokens=1024,
            temperature=0.2
        )
        return resp.choices[0].message['content']
    except Exception as e:
        return f"[LLM error] {str(e)}"

def call_local_llm(prompt):
    try:
        import requests
        url = LMSTUDIO_URL.rstrip('/') + '/api/generate'
        payload = {'prompt': prompt, 'max_new_tokens': 512}
        r = requests.post(url, json=payload, timeout=60)
        r.raise_for_status()
        data = r.json()
        return data.get('text') or data.get('result') or ''
    except Exception as e:
        return f"[Local LLM error] {str(e)}"

def generate_ai_response(conversation: Conversation, user_message: str):
    last_msgs = list(conversation.messages.order_by('-timestamp')[:6])[::-1]
    messages_for_model = []
    for m in last_msgs:
        role = 'user' if m.sender == 'user' else 'assistant'
        messages_for_model.append({'role': role, 'content': m.content})
    prompt = user_message
    if USE_LOCAL_LLM and LMSTUDIO_URL:
        return call_local_llm(prompt)
    else:
        return call_openai_chat(prompt, messages_for_model)

def summarize_conversation(conversation_id: int, depth: str = 'short'):
    conv = Conversation.objects.prefetch_related('messages').get(id=conversation_id)
    all_text = '\n'.join([f"{m.sender}: {m.content}" for m in conv.messages.all()])
    prompt = f"Summarize the following conversation into a {'detailed' if depth=='long' else 'concise'} summary. Also extract key topics, decisions, and action items.\n\n{all_text}"
    if USE_LOCAL_LLM and LMSTUDIO_URL:
        return call_local_llm(prompt)
    else:
        return call_openai_chat(prompt)
