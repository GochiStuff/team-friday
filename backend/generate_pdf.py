from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_sample_rfp(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Request for Proposal: Enterprise AI Automation System")
    
    c.setFont("Helvetica", 12)
    y = height - 80
    
    content = [
        "Client: Global Financial Corp",
        "Date: December 17, 2025",
        "",
        "1. Executive Summary",
        "Global Financial Corp is seeking a vendor to develop an AI-powered proposal automation tool.",
        "The goal is to streamline our sales process by automatically analyzing RFPs and generating drafts.",
        "",
        "2. Scope of Work",
        "- The system must be a web-based application.",
        "- Users should be able to upload PDF documents.",
        "- Key requirements must be extracted automatically.",
        "- The system should suggest pricing based on complexity.",
        "- It must retrieve similar past proposals from a knowledge base.",
        "",
        "3. Technical Requirements",
        "- Backend: Python (FastAPI preferred).",
        "- Frontend: Modern JavaScript Framework (React/Next.js).",
        "- AI capabilities: LLM integration for text generation.",
        "- Security: Data must remain local or secure.",
        "",
        "4. Timeline",
        "The project needs to be delivered within 4 weeks as an MVP.",
        ""
    ]
    
    for line in content:
        c.drawString(50, y, line)
        y -= 20
        
    c.save()
    print(f"Created {filename}")

if __name__ == "__main__":
    create_sample_rfp("sample_rfp.pdf")
