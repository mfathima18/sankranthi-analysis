# Sankranthi / Pongal 2027 South India Market & Sentiment Analysis Pipeline

A comprehensive, AI-driven market intelligence, agricultural economics, and cultural sentiment analysis pipeline powered by Python, LangChain, Google's Gemini API (`gemini-3.5-flash-lite`), and Google Search grounding.

## Table of Contents

1. Project Overview
2. Architecture & Code Breakdown
3. Prompt Engineering & Analytical Framework (Tasks 1–10)
4. Prerequisites & Installation
5. Configuration
6. Usage & Execution
7. Important Implementation Notes
8. Output Specification
9. Troubleshooting

---

## 1. Project Overview

This project executes a multidisciplinary research pipeline designed to evaluate cultural, business, consumer, tourism, and agricultural harvesting sentiment ahead of the Sankranthi / Pongal 2027 festival season (approximately January 14–17, 2027).

**Research Period:** December 2026 – January 2027.

### States Covered

- **Andhra Pradesh:** Bhogi, Sankranti, Kanuma, Mukkanuma.
- **Telangana:** Bhogi, Sankranti, Kanuma, Mukkanuma.
- **Tamil Nadu:** Bhogi, Thai Pongal, Mattu Pongal, Kaanum Pongal.
- **Kerala:** Makaravilakku, Sabarimala pilgrimage activity, and local seasonal observances.
- **Karnataka:** Makara Sankranti, Suggi, and Ellu-Bella traditions.

The system emphasizes evidence-based analysis, source provenance, strict data validation, non-fabrication policies, and machine-readable JSON outputs suitable for downstream data ingestion, dashboards, and automated reporting.

## 2. Architecture & Code Breakdown

The project uses Python, python-dotenv, and langchain-google-genai.

### A. Environment & Dependencies Initialization

```python
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
```

`load_dotenv()` loads environment variables from the local `.env` file, ensuring sensitive API credentials are separated from source code.

### B. LLM Client Configuration

```python
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    max_output_tokens=65536,
    max_retries=2,
)
```

- `model`: Specifies the Gemini model.
- `google_api_key`: Retrieves the API key securely from environment variables.
- `max_output_tokens`: Sets the requested maximum output-token budget, subject to model and API limits.
- `max_retries`: Configures retries for supported transient failures.

### C. Google Search Grounding Binding

```python
llm_with_search = llm.bind_tools([
    {"google_search": {}}
])
```

This binds Google Search as a tool, subject to support in the installed Gemini API and LangChain integration. It helps retrieve current information, including regional news, agricultural market information, weather updates, and source URLs.

### D. Invocation & Telemetry Output

```python
response = llm_with_search.invoke(
    """Your complete system prompt here"""
)

print("Type of response:", type(response).__name__)
print("Answer:", response.content)
print("Token usage:", response.usage_metadata)
```

The script captures:

- Response object type (`AIMessage`).
- Generated response content.
- Token usage metadata, when provided by the API.

## 3. Prompt Engineering & Analytical Framework (Tasks 1–10)

The analytical framework assigns four expert perspectives:

1. Senior South Indian Market Research Analyst.
2. Cultural Intelligence Analyst.
3. Agricultural Economist.
4. Business Sentiment Analyst.

### Breakdown of the 10 Analytical Tasks

| Task | Module Name | Detailed Responsibilities |
|---|---|---|
| 1 | Business Region Identification | Identifies metropolitan cities, Tier 2/3 commercial hubs, agricultural districts, trading centres, and pilgrimage/tourism regions across all five states. |
| 2 | Reliable Data Sourcing | Identifies official, business, regional news, and digital sentiment sources with URLs, publication dates, and retrieval dates. |
| 3 | Cultural Sentiment Analysis | Evaluates local traditions, festivals, fairs, pilgrimages, and regional cultural differences. |
| 4 | Business & Consumer Sentiment | Evaluates retail, textiles, electronics, FMCG, sweets, commodities, hospitality, logistics, dairy/poultry, and entertainment. |
| 5 | Harvesting & Agricultural Sentiment | Tracks paddy, sugarcane, maize, groundnut, sesame, jaggery, pulses, coconut, and horticulture. |
| 6 | Dual-Metric Sentiment Scoring | Assigns sentiment scores from -1.00 to +1.00 and confidence scores from 0 to 100 across five dimensions. |
| 7 | Historical Benchmarking | Compares 2027 indicators with 2026 and 2025, identifying unavailable historical information. |
| 8 | Regional Consolidation | Consolidates insights at state, district/city, and sector levels. |
| 9 | Data Quality & Validation Rules | Enforces missing-data handling, ISO 8601 dates, multi-source verification, deduplication, and fact/forecast separation. |
| 10 | Final JSON & Analyst Summary | Generates structured JSON and an executive conclusion addressing seven strategic questions. |

## 4. Prerequisites & Installation

### System Requirements

- Python 3.9 or higher.
- Google Gemini API key from Google AI Studio.
- Visual Studio Code or another Python IDE.
- Internet connection for API access and search grounding.

### Installation

Clone the repository:

```bash
git clone https://github.com/Raghavendrayenagandula/task-1.git

cd task-1
```-

Create a virtual environment.

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install python-dotenv langchain-google-genai
```

## 5. Configuration

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GOOGLE_API_KEY=your_actual_google_gemini_api_key_here
```

Ensure your `.gitignore` contains:

```gitignore
.env
.venv/
venv/
__pycache__/
*.pyc
```

**Security Warning:** Never commit your actual API key or `.env` file to GitHub.

## 6. Usage & Execution

Run the Python script:

```bash
python simple_tut.py
```

### Saving Output Directly to a JSON File

The generated response can be saved as a JSON file:

```python
import json

with open(
    "sankranthi_pongal_2027_analysis.json",
    "w",
    encoding="utf-8"
) as f:
    f.write(response.content)
```

For production use, validate the response using `json.loads()` before saving it as a trusted JSON artifact.

## 7. Important Implementation Notes

### Activating Google Search Grounding

The project creates two LLM instances:

- `llm`: Base Gemini model.
- `llm_with_search`: Gemini model with Google Search tool binding.

To use the search-enabled instance, invoke:

```python
response = llm_with_search.invoke(
    """Your complete system prompt here"""
)
```

Instead of:

```python
response = llm.invoke(
    """Your complete system prompt here"""
)
```

### Handling Tool Call Responses

Depending on the installed LangChain integration version, inspect:

```python
print(response.tool_calls)
print(response.content)
print(response.usage_metadata)
```

Grounding metadata and citations should be checked when available. Tool binding alone does not guarantee that every response uses Google Search.

## 8. Output Specification

The expected output is a UTF-8 machine-readable JSON object.

### Output Requirements

| Field | Specification |
|---|---|
| Dates | ISO 8601 format (YYYY-MM-DD) |
| Sentiment Score | Floating-point number between -1.00 and +1.00 |
| Confidence Score | Integer between 0 and 100 |
| Missing Data | Explicit `null` values |
| Source Provenance | Source URLs, publication dates, and retrieval dates |
| Regional Analysis | State, district/city, and sector levels |
| Historical Analysis | 2027 comparison with 2026 and 2025 where data exists |

### Expected Console Output

```text
Response Type: AIMessage

Answer: JSON response containing state-wise
cultural, business, consumer, tourism,
and agricultural sentiment
