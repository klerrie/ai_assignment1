# 🧠 Multi-Task Text Utility for Customer Support

This project implements a helper that answers customer-support questions with **structured JSON** and logs performance metrics.

---

## 🚀 Features
- Returns valid JSON with:  
  `answer`, `confidence`, `actions`, `metrics`
- Logs **tokens**, **latency**, and **cost**
- Uses **instruction-based prompt engineering**
- Optional **moderation fallback** for unsafe inputs

---

## 🏗️ Project Structure
ai_assignment1/
├── README.md
├── prompts/
│ └── main_prompt.txt
├── src/
│ ├── run_query.py
│ └── safety.py
├── metrics/
│ └── metrics.json
├── reports/
│ └── PI_report_en.md
└── tests/
└── test_core.py

## Install the Required Packages
   pip install -r requirements.txt 

## Run the Project
   python src/run_query.py "Your question here"
