
import os
import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from groq import Groq
from dotenv import load_dotenv


# ==========================================
# ENVIRONMENT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

# Load environment variables from project root
load_dotenv(dotenv_path=ENV_FILE, override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError(
        f"GROQ_API_KEY is missing. Please check your .env file at: {ENV_FILE}"
    )

client = Groq(api_key=api_key)


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="AI Business Assistant",
    description="AI-powered business lead assessment and email generation",
    version="1.0.0"
)


# ==========================================
# REQUEST MODELS
# ==========================================

class Lead(BaseModel):
    name: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    industry: str = Field(..., min_length=1)
    country: str = Field(..., min_length=1)


class EmailRequest(BaseModel):
    name: str = Field(..., min_length=1)
    company: str = Field(..., min_length=1)
    industry: str = Field(..., min_length=1)
    purpose: str = Field(..., min_length=1)


# ==========================================
# HOME API
# ==========================================

@app.get("/")
def home():
    return {
        "message": "AI Business Assistant API running",
        "features": [
            "Lead Assessment",
            "Email Generator",
            "Workflow Generation"
        ]
    }


# ==========================================
# FEATURE 1: BUSINESS LEAD ANALYSIS
# ==========================================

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
                    "content": (
                        "You are a professional business lead analyst. "
                        "Return valid JSON only."
                    )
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

        if not ai_text:
            raise ValueError("Empty response from Groq")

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
        list_fields = [
            "opportunities",
            "positive_factors",
            "unknown_factors"
        ]

        for field in list_fields:
            if not isinstance(result[field], list):
                raise ValueError(f"{field} must be a list")

        return {
            "analysis": result
        }

    except Exception as e:
        print("Lead analysis error:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to generate valid lead analysis"
        )


# ==========================================
# FEATURE 2: BUSINESS EMAIL GENERATOR
# ==========================================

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
        - Do not invent company details or facts.
        - Return only the email content.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional business email writer. "
                        "Write clear and personalized business emails."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5
        )

        email = response.choices[0].message.content

        if not email:
            raise ValueError("Empty email response from Groq")

        return {
            "email": email
        }

    except Exception as e:
        print("Email generation error:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to generate email"
        )

# -----------------------------------------
# WORKFLOW GENERATION
# -----------------------------------------

class WorkflowRequest(BaseModel):
    process_name: str = Field(..., min_length=1)
    department: str = Field(..., min_length=1)
    current_process: str = Field(..., min_length=1)
    main_problem: str = Field(..., min_length=1)
    automation_goal: str = Field(..., min_length=1)


@app.post("/generate-workflow")
def generate_workflow(data: WorkflowRequest):

    try:
        prompt = f"""
You are an expert business process automation consultant.

Analyze the following company process and create a practical
step-by-step automation workflow.

Process Name: {data.process_name}
Department: {data.department}
Current Process: {data.current_process}
Main Problem: {data.main_problem}
Automation Goal: {data.automation_goal}

Return ONLY valid JSON in this format:

{{
    "problem_summary": "Short explanation of the problem",
    "root_causes": [
        "Cause 1",
        "Cause 2"
    ],
    "workflow_steps": [
        {{
            "step": 1,
            "title": "Step title",
            "description": "What happens in this step",
            "tool": "Suggested tool"
        }}
    ],
    "recommended_tools": [
        "Tool 1",
        "Tool 2"
    ],
    "approval_checkpoints": [
        "Approval required from manager"
    ],
    "expected_benefits": [
        "Benefit 1",
        "Benefit 2"
    ]
}}

Make the workflow realistic and suitable for a small or medium-sized company.
Do not claim that the workflow has actually been executed.
"""

        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You generate practical business automation workflows. Return valid JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3
        )

        result = completion.choices[0].message.content

        if not result:
            raise ValueError("The AI returned an empty response.")

        # Remove possible Markdown code fences
        result = result.strip()
        if result.startswith("```"):
            result = result.split("\n", 1)[1]
            result = result.rsplit("```", 1)[0].strip()

        workflow_data = json.loads(result)

        return {
            "success": True,
            "workflow": workflow_data
        }

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="AI returned an invalid workflow format. Please try again."
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Workflow generation failed: {str(e)}"
        )