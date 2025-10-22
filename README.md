# AI-Powered Job Application Email Generator

## Overview
This project is an intelligent email generation system that automatically drafts **professional, personalized, and concise job application emails** based on a given job description.  
It uses multiple AI agents to produce different writing tones and styles, evaluates them, and selects the best-performing email automatically.

---

## Key Features

### Multi-Tone Email Generation
The system creates **three distinct versions** of a job application email:
1. **Formal Email Applicant** – Professional, polished, and detailed.
2. **Personable Email Applicant** – Friendly, conversational, and engaging.
3. **Concise Email Applicant** – Short, clear, and to the point.

Each agent analyzes the provided **job description**, **resume**, and **professional summary** to generate a tailored and contextually relevant email.

---

### Intelligent Email Selection
After generating three email drafts, a **Best Email Selector Agent** evaluates them based on:
- Professional tone  
- Clarity and relevance  
- Personalization  
- Overall impact  

It then selects the best email version automatically.

---

### Guardrails for Professional Tone
To maintain professionalism and prevent unintentional tone or content violations, a **Guardrail Agent** performs:
- **Tone checks** (detecting overly casual, arrogant, or desperate language)
- **Unprofessional content filtering**

This ensures that all generated emails maintain a professional standard suitable for recruiter communication.

---



---

## How It Works

1. **Load environment variables** using `dotenv`.
2. **Extract text** from your resume PDF and professional summary.
3. **Define three AI agents** for formal, personable, and concise email generation.
4. **Run all three agents asynchronously** to generate diverse email drafts.
5. **Perform tone and professionalism checks** using a Guardrail agent.
6. **Select and display the best email** automatically using the Best Email Selector Agent.

---

## Technology Stack

| Component | Description |
|------------|-------------|
| **Python 3.11+** | Core programming language |
| **OpenAI Agents SDK** | For defining and managing AI agents |
| **pypdf** | Extracts text from PDF resumes |
| **python-dotenv** | Manages environment variables |
| **asyncio** | Enables asynchronous agent execution |
| **pydantic** | Provides structured data validation for guardrails |

---

## Example Workflow

1. Run the script:

   ```bash
   uv run Email_Agent.py

