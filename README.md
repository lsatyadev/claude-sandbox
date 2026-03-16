
# Claude Code Docker Sandbox (OpenRouter)

This project runs a **local Docker sandbox** that can execute code and call LLMs through OpenRouter using an API key.  
The LLM runs in the cloud while your laptop runs the sandbox environment.

---

# Architecture

Laptop
│
├─ Docker Container (Claude Sandbox)
│   ├─ Python runtime
│   ├─ workspace for scripts
│   └─ API calls
│
└─ OpenRouter API → Remote LLMs

Your laptop only runs the sandbox and sends API requests.

---

# Prerequisites

Install:

- Docker Desktop
- Python (only needed if running scripts locally)

Recommended laptop specs:

- CPU: Intel i3 or higher
- RAM: 16GB (recommended for Docker + sandbox)
- OS: Windows 10/11 with WSL2

---

# Project Structure

claude-sandbox/
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── workspace/
│   └── test-llm.py
│
User folder (recommended for secrets)
│
└── C:\Users\<username>\.sandbox\config.env

---

# config.env Example

Store this **outside the project folder** (recommended):

OPENROUTER_API_KEY=your_api_key_here

OPENROUTER_BASE_URL=https://openrouter.ai/api/v1

MODEL=anthropic/claude-3.5-sonnet

---

# Build the Docker Image

Run this only when:

- Dockerfile changes
- requirements.txt changes

Command:

docker compose build

---

# Start the Sandbox

docker compose up -d

This will start the container in background mode.

---

# Stop the Sandbox

docker compose down

---

# Restart Sandbox (after env change)

If you modify config.env:

docker compose down
docker compose up -d

No rebuild required.

---

# Enter the Container

docker exec -it claude-sandbox bash

---

# Verify Environment Variables

docker exec -it claude-sandbox env | grep MODEL

Example output:

MODEL=anthropic/claude-3.5-sonnet

---

# Run LLM Test Script

Inside container:

python test-llm.py

This will send a request to OpenRouter and print the model response.

---

# When to Rebuild

Rebuild only when:

Dockerfile changes
requirements.txt changes
base image changes

Command:

docker compose build --no-cache

---

# Troubleshooting

## Python not found

Use:

python3

## requests module missing

Install inside container:

pip install requests

Or add it to requirements.txt.

## OpenRouter 404 error

Check privacy settings:

https://openrouter.ai/settings/privacy

Some models require different data policies.

---

# Security Best Practices

Do NOT store API keys in the project repository.

Store them in:

C:\Users\<username>\.sandbox\config.env

---

# Useful Commands

Start container

docker compose up -d

Stop container

docker compose down

Enter container

docker exec -it claude-sandbox bash

Check logs

docker compose logs -f

---

# Notes

Your laptop runs only:

- Docker sandbox
- code execution
- API calls

The heavy AI computation runs remotely through OpenRouter.
