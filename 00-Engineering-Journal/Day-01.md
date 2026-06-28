# Day 01 — Building My First Local AI API

**Date:** 28 June 2026

---

# Objective

Set up a professional AI development environment on my new MacBook Air M5 and build my first AI-powered REST API using FastAPI and Ollama.

---

# Today's Achievement

Successfully built a local AI API running entirely on my MacBook.

The application can answer questions using a local Llama 3.2 model without requiring OpenAI or any cloud service.

---

# Architecture

```
Browser
    │
HTTP Request
    │
▼
FastAPI
    │
▼
Python
    │
▼
Ollama
    │
▼
Llama 3.2
    │
▼
JSON Response
```

---

# Component Explanation

## Browser

Acts as the client.

Sends HTTP requests to the API.

Example:

```
GET /ask?question=What is Docker?
```

---

## FastAPI

FastAPI is a modern Python framework used to build REST APIs.

Responsibilities:

* Receive HTTP requests
* Validate input
* Execute Python code
* Return JSON responses
* Generate API documentation automatically

Production Use Cases:

* AI inference APIs
* Microservices
* Backend services
* Internal enterprise APIs

---

## Python

Python contains the application logic.

Responsibilities:

* Receive the request from FastAPI
* Call Ollama
* Process the response
* Return structured JSON

---

## Ollama

Ollama allows Large Language Models to run locally.

Responsibilities:

* Manage downloaded models
* Serve models over HTTP
* Execute AI inference

Unlike ChatGPT, no internet connection or API key is required.

---

## Llama 3.2

The Large Language Model used for inference.

Responsibilities:

* Understand prompts
* Generate responses
* Explain technical concepts
* Write code

---

## JSON Response

FastAPI returns structured JSON.

Example:

```json
{
  "question": "What is Docker?",
  "answer": "Docker is..."
}
```

---

# Tools Installed

Development

* Homebrew
* Git
* GitHub CLI
* VS Code
* iTerm2
* Raycast
* Rectangle

Cloud & DevOps

* AWS CLI
* kubectl
* Helm
* k9s
* OrbStack

AI

* Ollama
* Llama 3.2

Programming

* Python 3.14
* uv

---

# Challenges Faced

## Homebrew PATH issue

Problem:

`brew: command not found`

Resolution:

Updated the shell configuration and reloaded the PATH.

---

## Ollama Connection Error

Problem:

FastAPI returned:

```
ConnectionError: Failed to connect to Ollama
```

Resolution:

Configured the Python client to connect explicitly to:

```
http://localhost:11434
```

---

## Uvicorn Not Found

Problem:

```
uvicorn: command not found
```

Resolution:

Activated the Python virtual environment and installed dependencies correctly.

---

# Key Learnings

* How REST APIs work.
* Difference between an AI model and an AI server.
* Running LLMs locally.
* FastAPI request lifecycle.
* Python virtual environments.
* Debugging backend applications using stack traces.

---

# Commands Learned

```
brew install
uv venv
source .venv/bin/activate
uv pip install
uvicorn main:app --reload
ollama run llama3.2
curl http://localhost:11434/api/tags
git init
git status
```

---

# Interview Questions

1. What is FastAPI?
2. Why is FastAPI faster than Flask?
3. What is ASGI?
4. What is Ollama?
5. What is the difference between an LLM and an inference server?
6. How does a REST API communicate with an AI model?
7. Why do we use virtual environments?

---

# Next Session

* Build a ChatGPT-style web interface
* Learn API documentation with Swagger
* Dockerize the application
* Push the project to GitHub
* Create the first GitHub release

---

# Personal Reflection

Today I transformed a brand-new MacBook into an AI development workstation and built my first working AI backend using FastAPI and a locally hosted Llama 3.2 model.

This marks the beginning of my AI Infrastructure engineering journey.

