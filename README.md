# 🚀 ProductPilot AI
### AI-Powered Product Decision Intelligence Platform

---

## 🖥️ Application Screenshots

### Platform Overview
![ProductPilot AI Overview](screenshots/Screenshot%202026-11-30%20at%207.07.19%E2%80%AFPM.png)

### Product Analytics
![Product Analytics Dashboard](screenshots/Screenshot%202026-11-30%20at%207.07.49%E2%80%AFPM.png)

![Product Analytics Dashboard](screenshots/Screenshot%202026-11-30%20at%207.09.00%E2%80%AFPM.png)

![Product Analytics Dashboard](screenshots/Screenshot%202026-11-30%20at%207.18.38%E2%80%AFPM.png)

### Feedback Intelligence
![Feedback Intelligence](screenshots/Screenshot%202026-11-30%20at%207.09.22%E2%80%AFPM.png)

### AI Product Strategy
![AI Product Strategy](screenshots/Screenshot%202026-11-30%20at%207.09.38%E2%80%AFPM.png)

### Product Assistant
![Product Assistant](screenshots/Screenshot%202026-11-30%20at%207.09.55%E2%80%AFPM.png)

---

ProductPilot AI is an intelligent product analytics platform designed to help product teams make data-driven decisions by combining quantitative product analytics, customer feedback intelligence, Retrieval-Augmented Generation (RAG), and multi-agent AI workflows.

Built around a simulated e-commerce platform called **ShopSphere**, ProductPilot AI transforms product data and customer feedback into actionable product insights and strategic recommendations.

---

## 🎯 Project Overview

Product teams often work with fragmented information—product metrics, customer reviews, support tickets, feature requests, and user behavior data.

ProductPilot AI brings these sources together into one AI-powered decision intelligence platform.

It helps answer:

- What is happening in the product?
- What are customers experiencing?
- What problems are customers repeatedly reporting?
- Which product opportunities should be prioritized?
- What actions should the product team take next?

---

## ✨ Key Features

### 📊 Product Analytics
- Customer analytics
- Product event analysis
- Feature request analysis
- Review analytics
- Support ticket analytics
- KPI-driven insights

### 💬 Customer Feedback Intelligence
- Retrieval-Augmented Generation (RAG)
- Semantic search across customer reviews and support tickets
- Evidence-based feedback analysis
- Recurring issue and theme identification

### 🤖 AI Product Strategy
- Combines quantitative analytics and qualitative feedback
- Product opportunity prioritization
- Actionable recommendations
- Supporting action plans
- Confidence and evidence limitations

### 🧠 Multi-Agent AI System
Specialized agents collaborate to answer product questions:

- Analytics Agent
- Feedback Intelligence Agent
- Product Strategy Agent
- Supervisor Agent

### 🔄 Intelligent Routing
The system routes questions according to user intent, allowing specialized agents to handle analytics, feedback, or strategic decision-making.

### 🛠️ MCP Integration
The project includes a Model Context Protocol (MCP) server exposing product intelligence capabilities as tools.

### 👤 Human-in-the-Loop
Strategic recommendations include an approval workflow to support human oversight.

### 💭 Conversational Product Assistant
A conversational interface supports contextual follow-up questions and session-based conversation memory.

---

## 🏗️ Architecture

```text
                    USER
                     │
                     ▼
            PRODUCTPILOT AI UI
                 Streamlit
                     │
                     ▼
             INTELLIGENT ROUTER
              /       │       \
             /        │        \
            ▼         ▼         ▼
       ANALYTICS   FEEDBACK   STRATEGY
         AGENT      AGENT      AGENT
            │         │          │
            ▼         ▼          ▼
       PostgreSQL   ChromaDB   Analytics +
       Analytics    Vector DB   Feedback Evidence
            │         │          │
            └─────────┴──────────┘
                     │
                     ▼
             PRODUCT INSIGHTS
                     │
                     ▼
          PRIORITIZED RECOMMENDATIONS
                     │
                     ▼
             HUMAN APPROVAL
```

---

## 🧠 AI Workflow

1. User submits a product-related question.
2. The system identifies the intent of the question.
3. The request is routed to the appropriate specialized agent.
4. The Analytics Agent retrieves quantitative insights from PostgreSQL.
5. The Feedback Agent retrieves relevant customer evidence through RAG.
6. The Product Strategy Agent synthesizes both sources when a strategic decision is required.
7. The system generates recommendations and supporting action plans.
8. Human approval can be used to review strategic recommendations.

---

## 🗃️ Dataset

ProductPilot AI uses a synthetic dataset representing the fictional e-commerce platform **ShopSphere**.

| Dataset | Records |
|---|---:|
| Customers | 5,000 |
| Product Features | 20 |
| Product Events | 50,000 |
| Customer Reviews | 10,000 |
| Support Tickets | 3,000 |
| Feature Requests | 1,000 |
| **Total** | **69,020** |

The dataset supports customer analytics, behavioral analysis, product opportunity prioritization, and customer feedback intelligence.

---

## 🔍 Retrieval-Augmented Generation (RAG)

The feedback intelligence system retrieves relevant customer feedback before generating responses.

### Implementation

- Customer reviews and support tickets
- Document processing and chunking
- Chunk size: 500
- Chunk overlap: 75
- Embedding model: `all-MiniLM-L6-v2`
- Embedding dimension: 384
- Vector database: ChromaDB
- Persistent vector storage

RAG allows the system to ground its responses in retrieved customer evidence rather than relying exclusively on the language model's general knowledge.

---

## 🤖 Multi-Agent System

### Supervisor Agent
Determines the appropriate route for a user query.

### Analytics Agent
Analyzes structured product data and generates quantitative findings.

### Feedback Agent
Retrieves customer reviews and support tickets to identify issues, recurring themes, and customer sentiment.

### Product Strategy Agent
Synthesizes analytics and customer feedback into prioritized product recommendations and action plans.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Data Processing | Pandas |
| Database | PostgreSQL |
| AI Framework | LangChain |
| Agent Workflow | LangGraph |
| LLM | Google Gemini |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers |
| Protocol | Model Context Protocol (MCP) |
| Testing | Custom Evaluation Framework |
| Version Control | Git |

---

## 📈 Evaluation

ProductPilot AI includes an evaluation framework to test core system behavior.

### Current Evaluation Results

| Metric | Result |
|---|---:|
| Total Tests | 6 |
| Passed | 6 |
| Failed | 0 |
| Pass Rate | **100%** |

The evaluation currently validates core routing behavior and system functionality.

---

## 🖥️ Application Modules

- **Overview** — Platform overview, system status, and capabilities
- **Product Analytics** — Quantitative product data analysis
- **Feedback Intelligence** — Customer feedback analysis using retrieval
- **AI Product Strategy** — Product prioritization and recommendations
- **Product Assistant** — Conversational interface for product intelligence

---

## 📂 Project Structure

```text
ProductPilot-AI/
│
├── data/
├── docs/
├── src/
│   └── productpilot/
│       ├── agents/
│       ├── graph/
│       ├── human_in_loop/
│       ├── mcp/
│       ├── rag/
│       ├── tests/
│       └── ui/
│
├── tests/
│   └── evaluation/
│       ├── test_cases.py
│       └── run_evaluation.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ProductPilot-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
DATABASE_URL=your_postgresql_connection_string
GOOGLE_API_KEY=your_google_api_key
```

### 5. Start the application

```bash
streamlit run src/productpilot/ui/app.py
```

---

## 🔐 Security

- API keys are stored in environment variables.
- Secrets should never be committed to GitHub.
- `.env` should remain excluded through `.gitignore`.
- Database credentials should be configured locally or through deployment secrets.

---

## 🚧 Future Improvements

- Persistent conversational memory
- More comprehensive agent evaluation
- Automated product opportunity scoring
- Advanced experimentation and A/B testing intelligence
- Production deployment
- Monitoring and observability
- Improved evidence relevance evaluation
- Automated recommendation tracking

---

## 👨‍💻 Project

**ProductPilot AI**  
AI-powered product decision intelligence for the fictional e-commerce platform ShopSphere.

*Built to explore the intersection of Product Analytics, Generative AI, RAG, Multi-Agent Systems, and Product Management.*

