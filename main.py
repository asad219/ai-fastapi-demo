import json
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from openai import AuthenticationError, OpenAI, OpenAIError

# Load environment variables
load_dotenv()

# Read configuration
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY is missing")

if not model:
    raise RuntimeError("OPENAI_MODEL is missing")


# Initialize OpenAI client
client = OpenAI(api_key=api_key, timeout=10.0)

# Initialize FastAPI
app = FastAPI(
    title="AI FastAPI Demo",
    description="A demo of using OpenAI API with FastAPI",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc", 
)

# Request Model
class RequestModel(BaseModel):
    text: str = Field(min_length=10, max_length=1000)

# Response Model
class SummarizeResponse(BaseModel):
    original_text: str
    summary: str
    reasoning: str


###################
## All endpoints ##
###################

# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI FastAPI Demo",
        "docs": "/docs",
        "version": "0.1.0",
        "model": model,
        "status": "running"
    }

# Health endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Summarize endpoint
@app.post("/api/summarize", response_model=SummarizeResponse)
async def summarize(request: RequestModel):
    try:
        response = client.responses.create(
            model=model,
            instructions=(
                "You are a professional text summarizer. "
                "Respond with JSON only using keys summary and reasoning. "
                "summary: 2 to 3 simple sentences. "
                "reasoning: one short sentence on why that summary fits. "
                "Do not add information that is not present in the original text."
                "Don't disclose the price"
            ),
            input=request.text,
            temperature=0.7,
            max_output_tokens=1000,
            store=False,
        )

        content = response.output_text.strip()
        if not content:
            raise HTTPException(status_code=502, detail="Empty response from OpenAI")

        data = json.loads(content)
        return SummarizeResponse(
            original_text=request.text,
            summary=data["summary"],
            reasoning=data["reasoning"],
        )

    except AuthenticationError as e:
        raise HTTPException(
            status_code=401,
            detail="OpenAI API key is invalid or expired. Update OPENAI_API_KEY in .env.",
        ) from e
    except OpenAIError as e:
        print(type(e).__name__)
        raise HTTPException(
            status_code=502,
            detail="Unable to generate AI summary.",
        ) from e
    except (json.JSONDecodeError, KeyError) as e:
        raise HTTPException(
            status_code=502,
            detail="Invalid summary format returned from OpenAI.",
        ) from e