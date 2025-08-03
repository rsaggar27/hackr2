from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uvicorn
from langgraph_runner import run_graph
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="HackRx API",
    description="Insurance document analysis API using LangGraph",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class HackRxRequest(BaseModel):
    documents: str
    questions: List[str]

class HackRxResponse(BaseModel):
    answers: List[str]

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "HackRx API is running"}

@app.get("/health")
async def health_check():
    """Detailed health check endpoint"""
    return {
        "status": "healthy",
        "api_version": "1.0.0",
        "framework": "FastAPI"
    }

@app.post("/hackrx/run", response_model=HackRxResponse)
async def run_hackrx(request: HackRxRequest):
    """
    Process insurance documents and answer questions using LangGraph.
    
    Args:
        request: Contains document URL and list of questions
        
    Returns:
        List of answers corresponding to the questions
    """
    try:
        # Validate input
        if not request.documents or not request.questions:
            raise HTTPException(
                status_code=400, 
                detail="Missing 'documents' URL or 'questions' list"
            )
        
        # Run the LangGraph pipeline
        answers = run_graph(request.documents, request.questions)
        
        return HackRxResponse(answers=answers)
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Internal server error: {str(e)}"
        )

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8001,
        reload=True
    ) 