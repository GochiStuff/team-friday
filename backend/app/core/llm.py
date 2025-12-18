from typing import List, Dict
import random

# Mock responses for demo purposes if no API key is present
def mock_analyze_requirements(text: str) -> Dict:
    return {
        "summary": "This RFP requests a comprehensive AI-driven proposal automation system. The client needs a web-based dashboard to manage RFPs, analyze PDFs, and generate drafts.",
        "key_requirements": [
            "PDF Upload and Text Extraction",
            "AI-based Requirement Analysis",
            "RAG (Retrieval-Augmented Generation) for past proposals",
            "Automated Proposal Drafting",
            "Win Probability Analysis"
        ],
        "tech_stack_requirements": ["Python", "FastAPI", "Next.js", "Vector DB"],
        "timeline": "4 weeks",
        "budget_indication": "Not specified"
    }

def mock_generate_draft(requirements: List[str], context: List[str]) -> str:
    return """
## Executive Summary
We are excited to propose SmartBid.AI, a cutting-edge solution tailored to your needs. Our platform leverages advanced Agentic AI to streamline your RFP process.

## Our Solution
Based on your requirements, we will deliver:
- **Intelligent Analysis**: Auto-extracts key info from PDFs.
- **Smart Retrieval**: Uses vector search to find relevant past success stories.
- **Automated Drafting**: Generates high-quality drafts in seconds.

## Implementation Plan
We propose a 4-week agile delivery phase, focusing on a React-based frontend and a scalable FastAPI backend.

## Pricing
Estimated investment: $50,000 - $75,000 depending on final meaningful scope. 
"""

def analyze_requirements(text: str) -> Dict:
    """
    Analyzes the RFP text to extract summary and requirements.
    In a real app, this would call OpenAI/Gemini.
    """
    # TODO: Add real LLM call here if API key exists
    return mock_analyze_requirements(text)

def generate_draft(requirements: Dict, context: List[str]) -> str:
    """
    Generates a proposal draft based on requirements and retrieved context.
    """
    # TODO: Add real LLM call here
    return mock_generate_draft(requirements.get("key_requirements", []), context)
