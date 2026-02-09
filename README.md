# Autonomous Insurance Claims Processing Agent

## Overview

This project implements a lightweight autonomous agent that processes First Notice of Loss (FNOL) insurance documents.
The system extracts key claim details, validates missing or inconsistent fields, classifies the claim, and routes it to the appropriate workflow using rule-based decision logic.

The goal of this solution is to demonstrate clear problem breakdown, modular code design, and intelligent workflow routing.



## Features

* FNOL field extraction from PDF or text documents
* Identification of missing mandatory fields
* Rule-based claim classification and routing
* Reasoning explanation for routing decisions
* REST API endpoint for automated claim processing
* Modular and production-ready project structure

## Routing Rules

* Estimated Damage < 25,000 → **Fast Track**
* Missing mandatory fields → **Manual Review**
* Description contains keywords such as *fraud*, *inconsistent*, or *staged* → **Investigation**
* Claim type = *injury* → **Specialist Queue**
* Otherwise → **Standard Processing**



## Project Structure

autonomous-claims-agent/
│
├── app/
│   ├── extractor/
│   ├── validator/
│   ├── routing/
│   ├── api/
│   └── utils/
│
├── data/
│   ├── demo_claim.txt
│   └── sample_fnol.pdf
│
├── main.py
├── requirements.txt
└── README.md



## Installation

Install dependencies:

pip install -r requirements.txt




## Run (CLI)

Process the demo claim:


python main.py

The output will be generated in JSON format:

{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}




## Run API

Start the FastAPI service:


uvicorn app.api.api:app --reload

Upload FNOL documents using the `/process_claim/` endpoint to receive routing decisions.



## Approach

1. Extract structured data from FNOL documents using pattern-based parsing.
2. Validate mandatory fields and identify missing values.
3. Apply rule-based routing logic to classify the claim.
4. Generate a clear reasoning explanation for transparency.
5. Expose the solution via a REST API for automation and integration.

---

## AI Usage

AI tools such as ChatGPT and GitHub Copilot were used to assist in:

* Designing modular project architecture
* Developing extraction and routing logic
* Generating documentation and improving code clarity








