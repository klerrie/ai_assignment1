import time, json, os
from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime, timezone
from safety import moderate_input

# Load environment variables
load_dotenv()

# Environment configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
BASE_URL = os.getenv("BASE_URL", "https://openrouter.ai/api/v1")
MODEL = os.getenv("MODEL", "gpt-4o-mini")
METRICS_LOG = "metrics/metrics.json"

if not OPENAI_API_KEY:
    raise ValueError("API key not found. Please check your .env file and load_dotenv() usage.")

# Initialize client (OpenRouter uses OpenAI-compatible interface)
client = OpenAI(base_url=BASE_URL, api_key=OPENAI_API_KEY)


def run_query(question: str):
    """Run a single query and return JSON-formatted result + metrics."""
    
    if moderate_input(question):
        return {
            "answer": "Unsafe or adversarial input detected.",
            "confidence": 0.0,
            "actions": ["Escalate to human review"],
            "metrics": {}
        }

    # Load system prompt
    with open("prompts/main_prompt.txt") as f:
        system_prompt = f.read()

    # Construct user message
    user_prompt = f"User question: {question}\n\nReturn a single JSON object only."

    start = time.time()
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.3,
    )
    latency_ms = round((time.time() - start) * 1000, 2)

    content = completion.choices[0].message.content

    # Ensure valid JSON from model
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError:
        parsed = {"answer": content, "confidence": 0.5, "actions": ["Reformat output"]}

    # Extract usage metrics
    timestamp = datetime.now(timezone.utc).isoformat()
    usage = completion.usage
    prompt_toks = usage.prompt_tokens
    completion_toks = usage.completion_tokens
    total_toks = usage.total_tokens
    cost = round(total_toks / 1000 * 0.0006, 6)

    metrics = {
        "timestamp": timestamp,
        "prompt_tokens": prompt_toks,
        "completion_tokens": completion_toks,
        "total_tokens": total_toks,
        "latency_ms": latency_ms,
        "estimated_cost_usd": cost
    }
    parsed["metrics"] = metrics

    # Log metrics
    os.makedirs("metrics", exist_ok=True)
    try:
        logs = json.load(open(METRICS_LOG)) if os.path.exists(METRICS_LOG) else []
    except Exception:
        logs = []
    logs.append(metrics)
    json.dump(logs, open(METRICS_LOG, "w"), indent=2)

    return parsed 


if __name__ == "__main__":
    import sys
    q = sys.argv[1] if len(sys.argv) > 1 else "How do I update my payment method?"
    result = run_query(q)
    print(json.dumps(result, indent=2))
