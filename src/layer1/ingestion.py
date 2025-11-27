import re
from urllib.parse import urlparse

def vet_input(text_or_url):
    """
    Validates input and checks for potential prompt injections.
    Returns a tuple (is_valid, message, cleaned_input).
    """
    if not text_or_url or not isinstance(text_or_url, str):
        return False, "Empty or invalid input", None

    # Basic Prompt Injection Patterns (simplified)
    injection_patterns = [
        r"ignore previous instructions",
        r"system prompt",
        r"you are a",
        r"act as",
        r"override",
    ]

    for pattern in injection_patterns:
        if re.search(pattern, text_or_url, re.IGNORECASE):
            return False, f"Potential prompt injection detected: {pattern}", text_or_url

    # Check if URL
    parsed = urlparse(text_or_url)
    if parsed.scheme and parsed.netloc:
        return True, "URL detected", text_or_url
    
    return True, "Text input accepted", text_or_url
