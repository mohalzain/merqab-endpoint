MERQ Endpoint
Overview

MERQ Endpoint is a FastAPI-based REST API that uses an OpenAI LLM to classify security incident reports based on their severity.

It analyzes the incident title and description and returns a classification (low, medium, or critical) along with a short explanation.

The API supports Arabic and English reports.

Project Structure
text
merq_endpoint/
├── src/
│   ├── llm.py
│   ├── main.py
│   ├── request_handler.py
│   └── validation_model.py
├── .env
├── .gitignore
└── venv/

Technologies
Python
FastAPI
Pydantic
OpenAI API
Python-dotenv
Uvicorn
Installation
1. Clone the repository
bash
git clone https://github.com/Qassim-Univ-Proj/LLM-endpoint.git
cd merq_endpoint

2. Create a virtual environment
bash
python -m venv venv


Activate it:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

3. Install dependencies
bash
pip install fastapi uvicorn pydantic openai python-dotenv

4. Configure environment variables

Create a .env file in the project root:

env
PASSWORD=your_password
OPENAI_API_KEY=your_openai_api_key


Replace the placeholder values with your actual credentials.

Running the API

From the project root directory, run:

bash
uvicorn main:app --reload --app-dir src


The API will run at:

text
http://127.0.0.1:8000


Interactive API documentation:

text
http://127.0.0.1:8000/docs

API Reference
Classify Security Incident

Endpoint: /llm/api

Method: POST

Content-Type: application/json

Request Body
json
{
    "password": "your_password",
    "title": "Unauthorized Access Detected",
    "description": "An unauthorized person attempted to access a restricted area."
}

Parameters
Parameter	Type	Description
password	string	API authentication password
title	string	Incident title
description	string	Incident description

All parameters are required.

Successful Response
json
{
    "status": "success",
    "classification": "medium",
    "description": "An unauthorized access attempt was detected, indicating a potential security concern."
}

Classification Levels
LOW

Non-urgent incidents without immediate safety or security risks.

Examples:

Routine maintenance.
Minor cosmetic damage.
False alarms.
General inquiries.
MEDIUM

Incidents involving potential safety hazards or suspicious activities that require timely attention.

Examples:

Suspicious activity without an immediate threat.
Minor property damage.
Unauthorized access to non-sensitive areas.
Equipment malfunctions.
CRITICAL

Incidents involving immediate danger to human life, safety, or critical infrastructure.

Examples:

Immediate danger to human life.
Active physical intrusion or violence.
Fire.
Hazardous leaks.
Structural collapse.
Critical infrastructure failure.
Classification Rules
Classification is always returned in lowercase English.
Allowed values are low, medium, and critical.
The explanation is generated in the same language as the incident report.
The explanation consists of one brief, objective sentence.
HTTP Status Codes
Status Code	Description
200	Request successfully processed.
403	Invalid request, missing Content-Type, invalid JSON, or incorrect password.
502	LLM failed to generate a response.
Request Processing
The client sends a POST request.
The API checks the Content-Type header.
The API verifies that the request contains JSON.
Pydantic validates the request fields.
The API checks the provided password.
The incident title and description are sent to the LLM.
The LLM generates a severity classification and explanation.
The API returns the result to the client.
Security
Keep API credentials in environment variables.
Never expose passwords or API keys in logs.
Never commit the .env file to Git.
Use HTTPS in production.
Consider implementing rate limiting and stronger authentication before public deployment.
License

Add your project's license here if applicable.