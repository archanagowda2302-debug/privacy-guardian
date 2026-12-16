
import re


PATTERNS = {
    "EMAIL": {
        "pattern": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "risk": 15
    },
    "PHONE": {
        "pattern": r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
        "risk": 15
    },
    "AADHAAR_LIKE": {
        "pattern": r"(?<!\d)\d{4}[\s-]?\d{4}[\s-]?\d{4}(?!\d)",
        "risk": 25
    },
    "IP_ADDRESS": {
        "pattern": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
        "risk": 10
    },
    "BANK_ACCOUNT_LIKE": {
        "pattern": r"(?i)\b(?:account|a/c|acct)\s*(?:number|no\.?|#)?\s*[:=-]?\s*(\d{9,18})\b",
        "risk": 25
    },
    "PAN_LIKE": {
        "pattern": r"\b[A-Z]{5}\d{4}[A-Z]\b",
        "risk": 25
    },
    "DATE_OF_BIRTH": {
        "pattern": r"(?i)\b(?:DOB|Date of Birth)\s*[:=-]?\s*(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\b",
        "risk": 15
    }
}


def detect_pii(text):
    findings = []

    for entity_type, details in PATTERNS.items():
        matches = re.finditer(details["pattern"], text)

        for match in matches:

            # Use only the sensitive value's position for redaction.
            if entity_type in ["BANK_ACCOUNT_LIKE", "DATE_OF_BIRTH"]:
                value = match.group(1)
                start, end = match.span(1)
            else:
                value = match.group(0)
                start, end = match.span()

            findings.append({
                "entity_type": entity_type,
                "value": value,
                "start": start,
                "end": end,
                "risk": details["risk"],
                "confidence": 0.95
            })

    # Prioritize explicitly labelled bank account numbers.
    findings.sort(
        key=lambda item: (
            item["start"],
            0 if item["entity_type"] == "BANK_ACCOUNT_LIKE" else 1
        )
    )

    # Remove duplicate or overlapping detections.
    filtered = []

    for item in findings:
        overlaps = any(
            item["start"] < existing["end"]
            and item["end"] > existing["start"]
            for existing in filtered
        )

        if not overlaps:
            filtered.append(item)

    return filtered
