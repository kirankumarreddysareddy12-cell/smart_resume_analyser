import re

def extract_email(text):
    match = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return match[0] if match else ""

def extract_phone(text):
    match = re.findall(r"\b\d{10}\b", text)
    return match[0] if match else ""

def extract_name(text):
    lines = text.split("\n")
    return lines[0][:40]

def parse_resume(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text)
    }
