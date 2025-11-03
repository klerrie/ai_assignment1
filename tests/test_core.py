import json, os, sys
from src.run_query import run_query


def test_json_schema():
    result = run_query("How do I change my account email?")
    assert isinstance(result, dict)
    assert "answer" in result
    assert isinstance(result["confidence"], float)
    assert isinstance(result["actions"], list)
    assert "metrics" in result
    print("✅ JSON schema validated.")

if __name__ == "__main__":
    test_json_schema()

