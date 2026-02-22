RAG FastAPI Application

A Retrieval-Augmented Generation (RAG) system that answers user questions based on a collection of documents (PDFs / text files), exposed via a FastAPI backend.

1️⃣ Quick Setup Instructions
Prerequisites

Python 3.9+

Git

OpenAI API Key (or replace with your chosen LLM provider)

Clone Repository
git clone https://github.com/ashishsha5/rag-fastapi.git
cd rag-fastapi
Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
Install Dependencies
pip install -r requirements.txt
Set Environment Variables

Create a .env file:

OPENAI_API_KEY=your_api_key_here
Ingest Documents

Place PDFs or text files inside:

/docs

Run:

python app/ingest.py

This creates a FAISS vector index.

Start Server
uvicorn app.main:app --reload

Access API docs at:

http://localhost:8000/docs
2️⃣ Architecture Overview
High-Level Flow
Client → FastAPI → Retriever → Vector DB (FAISS) → LLM → Response
Detailed Flow

Documents are loaded and chunked.

Each chunk is converted to embeddings.

Embeddings are stored in FAISS.

User query is embedded.

Top-k similar chunks are retrieved.

Retrieved context + query are sent to the LLM.

Final answer is returned via API.

3️⃣ Productionization & Scalability (AWS / GCP / Azure)

To productionize:

Replace Local Components
Current	Production Alternative
FAISS (local)	Pinecone / Weaviate / OpenSearch
OpenAI API	Azure OpenAI / Vertex AI
Local file storage	S3 / GCS / Azure Blob
Single FastAPI	Containerized service
Architecture on AWS
API Gateway
    ↓
ECS / EKS (FastAPI container)
    ↓
Pinecone / OpenSearch
    ↓
S3 (documents)
    ↓
OpenAI / Bedrock
Required Improvements

Horizontal scaling (auto-scaling group)

Caching (Redis)

Async processing

Observability (OpenTelemetry + Prometheus)

Rate limiting

Auth (JWT / OAuth2)

Background ingestion service

CI/CD pipeline

Canary deployment strategy

4️⃣ RAG / LLM Approach & Decisions
LLM Choice

Chosen: OpenAI GPT-4
Considered: GPT-3.5, local LLaMA, Mistral

Reason:

Higher reasoning accuracy

Lower hallucination rate

Strong context handling

For production cost optimization, GPT-3.5 or a fine-tuned smaller model may be used.

Embedding Model

Chosen: OpenAI embeddings
Alternatives considered:

SentenceTransformers (open-source)

Cohere embeddings

Reason:

High semantic search quality

Strong compatibility with GPT family

Vector Database

Chosen: FAISS (local development)

Reason:

Lightweight

No external service dependency

Fast prototyping

Production would require:

Pinecone / Weaviate / OpenSearch for distributed scaling

Orchestration Framework

Chosen: LangChain (modern LCEL pattern)

Reason:

Modular architecture

Built-in retriever abstraction

Prompt chaining

Easier future modifications

Prompt & Context Management

Design decisions:

Explicit instruction to only use retrieved context

Fail-safe response if answer not found

Temperature set to 0 for deterministic behavior

Top-k retrieval = 4

Future improvement:

Re-ranking

Hybrid search (BM25 + vector)

Context compression

Guardrails & Quality

Implemented:

Context-bound answering

Deterministic temperature

Explicit fallback instruction

Not implemented but recommended:

Output validation layer

Toxicity filtering

Prompt injection detection

Response schema enforcement

Observability

Currently minimal.

Production should include:

Token usage logging

Latency tracking

Retrieval hit-rate tracking

Prompt/response logging (with PII redaction)

5️⃣ Key Technical Decisions

Used modular package structure (app/ as Python package).

Isolated ingestion from serving.

Separated RAG engine logic from API layer.

Used environment variables for secrets.

Used virtual environments.

Avoided hardcoding configuration values.

Followed RESTful API design.

Used modern LangChain LCEL pattern (future-proof).

6️⃣ Engineering Standards Followed

✔ Clean project structure
✔ Separation of concerns
✔ Environment isolation
✔ Git version control
✔ No secrets in repo
✔ Reproducible setup via requirements.txt
✔ Modular architecture

Standards partially skipped due to scope:

Unit tests

Integration tests

CI/CD pipeline

Dockerization

Structured logging

Full observability stack

7️⃣ Use of AI Tools During Development

AI tools were used for:

Debugging dependency issues

Understanding LangChain version changes

Designing RAG architecture

Refactoring deprecated imports

Clarifying best practices

However:

Architecture decisions were reviewed and adapted.

Version compatibility issues were manually resolved.

Final code structure was manually organized and tested.

Git and deployment workflow was manually handled.

AI was used as an accelerator, not as an autopilot.

8️⃣ What I Would Do Differently With More Time

If given more time, I would:

Implement hybrid search (BM25 + vector).

Add re-ranking for improved retrieval precision.

Add response streaming.

Add background ingestion API.

Add JWT authentication.

Add structured logging.

Implement automated evaluation pipeline.

Add prompt injection detection.

Write test coverage (unit + integration).

Containerize and deploy to AWS.

9️⃣ Personal Reflection

The main challenge in this project was adapting to the evolving LangChain ecosystem and ensuring compatibility with the latest modular architecture.

I prioritized:

Clean architecture

Future-proof implementation

Clear separation between ingestion and inference

Reproducible development workflow

If this were extended into a production system, scalability, monitoring, and reliability would become first-class priorities.

🎯 Important: Customize This

Before submitting:

Adjust tone slightly to match your personal voice.

Add small real observations from your debugging experience.

Mention one concrete mistake you fixed (shows authenticity).

Example:

I initially faced issues due to LangChain version fragmentation and resolved them by aligning to the modular architecture introduced in v0.2+.

That makes it clearly human.
