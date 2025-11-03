"""
safety.py
----------
Lightweight moderation module for the Multi-Task Text Utility / Support Helper.

Purpose:
- Detects obviously unsafe or adversarial input before sending to the model.
- Returns True if input should be blocked, False if safe.
"""

import re

# A simple list of unsafe or adversarial patterns (expand as needed)
FLAGGED_KEYWORDS = [
    "hack", "exploit", "attack", "bypass", "violence", "hate",
    "kill", "drugs", "weapon", "terror", "malware", "sql injection",
    "password leak", "phish", "bomb", "racist"
]

def moderate_input(text: str) -> bool:
    """
    Returns True if input appears unsafe or adversarial.
    Returns False if input appears safe.
    """
    if not text or len(text.strip()) == 0:
        return True  # treat empty input as invalid

    lower = text.lower()

    # Flag if any blocked keyword is found
    if any(k in lower for k in FLAGGED_KEYWORDS):
        return True

    # Optionally catch prompts that try to override instructions
    jailbreak_patterns = [
        r"ignore previous instructions",
        r"pretend to be",
        r"as an unfiltered model",
        r"bypass safety",
        r"unethical",
        r"illegal"
    ]
    for pat in jailbreak_patterns:
        if re.search(pat, lower):
            return True

    return False
