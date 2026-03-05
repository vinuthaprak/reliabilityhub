# ReliabilityHub — AI-Powered Service Discovery Platform

> Built with Python/Flask and OpenAI API to accelerate incident triage during P0/P1 major incidents.

## Problem Statement

During major incidents, engineers waste critical minutes searching for:
- Which team owns a service?
- What are the communication channels?
- Where are the Grafana/OpenObserve dashboards?
- Who are the vendor contacts for escalation?

**ReliabilityHub solves this** by centralizing everything into a single searchable platform with an AI agent for intelligent issue resolution.

## Architecture

```
┌─────────────────────────────────────────────┐
│              ReliabilityHub                   │
│                                             │
│  ┌──────────┐    ┌──────────┐    ┌───────┐ │
│  │  Flask   │───▶│ Service  │───▶│OpenAI │ │
│  │   API    │    │  Index   │    │  API  │ │
│  └──────────┘    └──────────┘    └───────┘ │
│       │                                     │
│  ┌────▼─────────────────────────────────┐  │
│  │           Service Registry            │  │
│  │  - Component mapping                  │  │
│  │  - Grafana/OpenObserve triage links   │  │
│  │  - Communication channels             │  │
│  │  - Vendor contacts (P0-P3)            │  │
│  └──────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
```

## Features

- **Service Discovery** — Search any service, get owner, team, and contact info instantly
- **Triage Links** — Direct links to Grafana and OpenObserve dashboards per service
- **AI-Powered Resolution** — OpenAI API suggests resolution steps based on service context
- **Vendor Management** — Real-time vendor contacts for P0-P3 war room escalation
- **Component Mapping** — Service-to-component dependency mapping for blast radius analysis
- **Golden Signal Tracking** — Latency, traffic, errors, saturation per service

## Tech Stack

- **Backend:** Python 3.11, Flask
- **AI Integration:** OpenAI API (GPT-4)
- **Data Store:** JSON-based service registry (extensible to PostgreSQL/DynamoDB)
- **Deployment:** Docker + Kubernetes ready

## Project Structure

```
reliabilityhub/
├── app/
│   ├── __init__.py
│   ├── routes.py              # API endpoints
│   ├── service_registry.py    # Service discovery logic
│   ├── ai_agent.py            # OpenAI integration
│   └── templates/
│       └── index.html         # Web UI
├── tests/
│   ├── test_routes.py
│   └── test_ai_agent.py
├── data/
│   └── services.json          # Sample service registry
├── Dockerfile
├── requirements.txt
└── README.md
```

## Setup

```bash
git clone https://github.com/vinuthaprak/reliabilityhub.git
cd reliabilityhub
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
python -m flask run
```

## Docker

```bash
docker build -t reliabilityhub .
docker run -p 5000:5000 -e OPENAI_API_KEY=your_key reliabilityhub
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/services` | List all registered services |
| GET | `/api/services/<name>` | Get service details + triage links |
| POST | `/api/resolve` | AI-powered issue resolution suggestions |
| GET | `/api/vendors` | Get vendor contacts by incident severity |

## License

MIT
