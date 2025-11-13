from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from src.generator import generate_linkedin_post

router = APIRouter()


class GenerateRequest(BaseModel):
    topic: str
    language: str


class GenerateResponse(BaseModel):
    post: str


@router.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest):
    try:
        post = generate_linkedin_post(request.topic, request.language)
        return GenerateResponse(post=post)
    except ValueError as e:
        # Input validation errors
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        # Generic server error
        raise HTTPException(status_code=500, detail=f"Generation failed: {e}")
