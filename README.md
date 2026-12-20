<p align="center">
  <img src="assets/goplanr-logo.png" alt="Go Planner Logo" width="140" />
</p>

# ✈️ go-planner-agents
Multi-agent AI travel planner built with LangGraph, Groq, FastAPI, and PostgreSQL. Integrates AviationStack for flights and Tavily for live web search in a SaaS-style architecture ready for Render deployment.

![Go Planner Architecture](Gemini_Generated_Image_78c89f3c1dc71050.png)

An open-source AI travel planner that turns a natural-language trip request into a practical travel plan with flight suggestions, hotel ideas, and a day-by-day itinerary. The project uses a multi-agent workflow built with **LangGraph**, **LangChain**, **Groq**, **PostgreSQL**, and **FastAPI**.

## Why This Project?

Planning a trip usually means jumping between multiple websites, tools, and spreadsheets. Go Planner brings that flow into one experience by coordinating specialized agents through a stateful LangGraph workflow:

- **Flight-search agent** — gathers flight routes, schedules, and status context
- **Hotel-research agent** — finds accommodation ideas and neighborhood options
- **Itinerary-planning agent** — builds a practical day-by-day plan within budget
- **Response agent** — formats everything into a clear, actionable travel guide

## Features

- ✈️ **Flight research** using AviationStack
- 🏨 **Hotel suggestions** using Tavily real-time web search
- 🧠 **Multi-agent orchestration** with LangGraph
- 📝 **Structured itinerary generation** from natural-language prompts
- 🌐 **FastAPI backend** with a lightweight web interface
- 💾 **Conversation & trip persistence** using PostgreSQL
- ⚡ **Low-latency LLM inference** powered by Groq
- ☁️ **Deployment-ready** for Render

## Tech Stack

- **Runtime:** Python 3.10+
- **Backend:** FastAPI
- **Frontend:** Jinja2 + HTML / CSS / JavaScript
- **Orchestration:** LangGraph, LangChain
- **LLM Inference:** Groq
- **Database:** PostgreSQL
- **External APIs:** AviationStack API, Tavily API

## Project Structure

```text
.
├── assets/
│   ├── architecture.png    # Architecture diagram banner
│   └── goplanr-logo.png    # Go Planner logo
├── app.py                  # FastAPI app entry point
├── backend.py              # LangGraph travel workflow
├── requirements.txt        # Python dependencies
├── static/                 # Static frontend assets
├── templates/              # HTML templates
└── tools/                  # Flight and web search integrations