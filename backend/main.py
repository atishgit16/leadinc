
import os
from fastapi import FastAPI, HTTPException
import json
from pydantic import BaseModel
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Business Assistant")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")

client = Groq(api_key=api_key)


# Request Models

class Lead(BaseModel):
    name: str
    company: str
    industry: str
    country: str


class EmailRequest(BaseModel):
    name: str
    company: str
    industry: str
    purpose: str


# Home API

@app.get("/")
def home():
    return {"message": "AI Business Assistant API running"}


# Business Lead Analysis


@app.post("/classify-lead")
def classify_lead(lead: Lead):

    try:
        prompt = f"""
        Analyze this business lead for an international
        business conference.

        Lead details:
        Name: {lead.name}
        Company: {lead.company}
        Industry: {lead.industry}
        Country: {lead.country}

        Return JSON with these fields:
        {{
            "score": 0,
            "quality": "Hot, Warm, or Cold",
            "relevance": "High, Medium, or Low",
            "relevance_reason": "Explanation",
            "opportunities": ["Opportunity 1"],
            "positive_factors": ["Factor 1"],
            "unknown_factors": ["Unknown 1"],
            "next_action": "Recommended next action",
            "reason": "Explain the score"
        }}

        Rules:
        - Return valid JSON only.
        - No Markdown tables.
        - No HTML tags or br tags.
        - No Markdown formatting.
        - Use arrays for lists.
        - Never invent company information.
        - Identify missing information.
        - Do not assume decision-making authority.
        - Score must be an integer between 0 and 100.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a business lead analyst. Return valid JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            response_format={"type": "json_object"},
            temperature=0.2
        )

        ai_text = response.choices[0].message.content
        result = json.loads(ai_text)

        # Validate required fields
        required_fields = [
            "score",
            "quality",
            "relevance",
            "relevance_reason",
            "opportunities",
            "positive_factors",
            "unknown_factors",
            "next_action",
            "reason"
        ]

        for field in required_fields:
            if field not in result:
                raise ValueError(f"Missing field: {field}")

        # Validate score
        if isinstance(result["score"], bool):
            raise ValueError("Invalid score")

        score = int(result["score"])

        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100")

        result["score"] = score

        # Validate list fields
        for field in [
            "opportunities",
            "positive_factors",
            "unknown_factors"
        ]:
            if not isinstance(result[field], list):
                raise ValueError(f"{field} must be a list")

        return {"analysis": result}

    except Exception as e:
        print("Lead analysis error:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to generate valid lead analysis"
        )
@app.post("/generate-email")
def generate_email(request: EmailRequest):
    try:
        prompt = f"""
        Write a professional and personalized business email.

        Recipient Name: {request.name}
        Company: {request.company}
        Industry: {request.industry}
        Purpose: {request.purpose}

        Requirements:
        - Add a suitable subject line.
        - Use professional and simple English.
        - Personalize the email.
        - Keep it concise.
        - Include a professional closing.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional business email writer."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5
        )

        email = response.choices[0].message.content

        return {"email": email}

    except Exception as e:
        print("Email generation error:", repr(e))
        raise HTTPException(
            status_code=502,
            detail="Unable to generate email"
        )