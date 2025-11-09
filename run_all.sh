#!/usr/bin/env bash
set -e
echo "This script helps you start the app locally using docker-compose (requires Docker)."
echo "Make sure you have set OPENAI_API_KEY in your environment if using OpenAI."

docker-compose up --build
