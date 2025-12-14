from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
from analyzer import RepositoryAnalyzer

app = FastAPI(title="GitHub Repository Evaluator", version="1.0.0")

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RepositoryRequest(BaseModel):
    url: str

class EvaluationResponse(BaseModel):
    score: int
    rating: str
    summary: str
    roadmap: List[str]
    details: dict

@app.get("/")
async def root():
    return {"message": "GitHub Repository Evaluator API", "version": "1.0.0"}

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "GitHub Repository Evaluator"}

@app.post("/evaluate", response_model=EvaluationResponse)
async def evaluate_repository(request: RepositoryRequest):
    """
    Evaluate a GitHub repository and return score, summary, and roadmap.
    """
    try:
        analyzer = RepositoryAnalyzer()
        result = analyzer.analyze(request.url)
        return EvaluationResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error analyzing repository: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

