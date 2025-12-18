from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
import uuid
from app.core.parser import extract_text_from_pdf

router = APIRouter()

UPLOAD_DIR = "app/data/uploads"

@router.post("/upload")
async def upload_rfp(file: UploadFile = File(...)):
    """
    Uploads an RFP PDF, saves it, and extracts text.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDFs allowed.")

    # Generate unique filename
    file_id = str(uuid.uuid4())
    file_extension = file.filename.split(".")[-1]
    saved_filename = f"{file_id}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, saved_filename)

    # Save to disk
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not save file: {str(e)}")

    # Extract Text
    extracted_text = extract_text_from_pdf(file_path)

    if not extracted_text:
         raise HTTPException(status_code=400, detail="Could not extract text from PDF. It might be empty or scanned.")

    return {
        "status": "success",
        "file_id": file_id,
        "filename": file.filename,
        "extracted_text": extracted_text,
        "preview": extracted_text[:200]
    }

from pydantic import BaseModel
from app.core.llm import analyze_requirements, generate_draft
from app.core.rag import retrieve_context
from app.core.logic import calculate_win_probability, estimate_pricing

class AnalyzeRequest(BaseModel):
    text: str

@router.post("/analyze")
async def analyze_rfp(request: AnalyzeRequest):
    """
    Performs the full Agentic Analysis on the RFP text.
    1. Extract key requirements (Analysis Agent)
    2. Retrieve similar past content (Retrieval Agent)
    3. Generate Draft (Drafting Agent)
    4. Calculate Metrics (Win/Pricing)
    """
    # 1. Analysis
    analysis = analyze_requirements(request.text)
    
    # 2. Retrieval
    # We search using the summary or the first few requirements
    search_query = analysis.get("summary", "")[:200]
    context = retrieve_context(search_query)
    
    # 3. Draft
    draft = generate_draft(analysis, context)
    
    # 4. Metrics
    win_prob = calculate_win_probability(analysis)
    pricing = estimate_pricing(analysis)
    
    return {
        "analysis": analysis,
        "similar_proposals": context,
        "proposal_draft": draft,
        "win_probability": win_prob,
        "pricing_estimate": pricing
    }
