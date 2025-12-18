# SmartBid.AI (MVP)

Enterprise RFP Automation Prototype for EY Techathon.

## Architecture
- **Frontend**: Next.js 15 (React), Tailwind CSS v4, Lucide Icons.
- **Backend**: FastAPI (Python), PyPDF2, FAISS (Vector DB), Sentence-Transformers.
- **AI/ML**: Mocked Agentic Workflow for consistent demo performance.

## Setup & Run

### 1. Backend (Python)
Prerequisites: Python 3.9+
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Server runs at: `http://localhost:8000`

### 2. Frontend (Next.js)
Prerequisites: Node.js 18+
```bash
cd frontend
npm install
npm run dev
```
App runs at: `http://localhost:3000`

## Demo Walkthrough
1. Go to `localhost:3000`.
2. Upload a sample RFP PDF (or any PDF).
3. Watch the system:
   - Extract text.
   - Analyze requirements.
   - Retrieve similar past proposals (Mock RAG).
   - Generate a draft proposal.
   - Predict Win Probability & Pricing.

## Key Files
- `backend/app/core/llm.py`: Mock LLM logic (Replace with real API for prod).
- `backend/app/core/rag.py`: Vector search logic.
- `frontend/components/AnalysisDashboard.tsx`: Main UI.
