from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Trigger reload
from app.api import router

app = FastAPI(title="SmartBid.AI API", version="1.0.0")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For hackathon/local dev, allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
from app.agents_api import router as agents_router
app.include_router(agents_router, prefix="/api/v1")


@app.get("/")
def read_root():
    return {"message": "SmartBid.AI Backend is running"}
