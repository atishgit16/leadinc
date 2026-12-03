# Leadinc

## AI-Powered Business Lead Assessment & Email Generation Platform

Leadinc is an AI-powered application designed to help businesses evaluate potential leads and generate personalized professional emails. It uses Groq AI to analyze lead information, identify business opportunities, and create relevant email drafts.

## Features

- Lead Assessment: Analyze business leads using AI.
- Lead Scoring: Evaluate lead quality and relevance.
- Business Insights: Identify positive factors, unknown factors, and potential opportunities.
- AI Email Generation: Generate personalized professional email drafts.
- Email Editing: Review and customize generated emails.
- Download: Download generated email content.

## Tech Stack

- Python: Backend development
- Streamlit: Frontend interface
- FastAPI: REST API
- Groq AI: AI-powered analysis and generation
- Pydantic: Data validation
- Requests: API communication

## Project Structure

```text
leadinc/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md


Installation & Setup
1. Clone the repository
Bash
git clone [https://github.com/atishgit16/leadinc.git](https://github.com/atishgit16/leadinc.git)
cd leadinc
2. Create a virtual environment
Bash
python -m venv .venv
Activate it on Windows:

PowerShell
.\.venv\Scripts\Activate.ps1
3. Install dependencies
Bash
pip install -r requirements.txt
pip install -r backend/requirements.txt
4. Configure environment variables
Create a .env file in the project root:

Code snippet
GROQ_API_KEY=your_groq_api_key
Keep your API key private. Never upload .env to GitHub.

5. Start the FastAPI backend
Open a terminal:

PowerShell
cd backend
uvicorn main:app --reload
Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

6. Start the Streamlit frontend
Open another terminal from the project root:

PowerShell
python -m streamlit run frontend/app.py
Frontend URL:

http://localhost:8501

Deployment
Source Code: GitHub

Backend: Render

Frontend: Streamlit Community Cloud

Configure the deployed backend URL using the API_BASE_URL Streamlit secret.

Security
Store API keys in environment variables.

Never commit .env files.

Keep sensitive credentials out of public repositories.

Author
Atish Ghanekar

GitHub: @atishgit16

Leadinc – Turning business leads into meaningful opportunities with AI.
