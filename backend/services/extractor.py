import re
import unicodedata
from typing import Optional, Dict

def clean_text(text: str) -> str:
    lines = text.split('\n')
    cleaned_lines = [re.sub(r'\s+', ' ', line).strip() for line in lines]
    return "\n".join(cleaned_lines)

def normalize_for_matching(text: str) -> str:
    """
    Lowercases and removes accents for matching purposes.
    """
    text = text.lower()
    text = unicodedata.normalize('NFD', text).encode('ascii', 'ignore').decode("utf-8")
    return text

def extract_email(text: str) -> Optional[str]:
    email_regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    match = re.search(email_regex, text)
    return match.group(0) if match else None

def extract_phone(text: str) -> Optional[str]:
    # French format
    fr_phone_pattern = r'(?:(?:\+|00)33|0)\s*[1-9](?:[\s.-]*\d{2}){4}'
    
    match = re.search(fr_phone_pattern, text)
    if match:
        return match.group(0)
    
    # International format
    intl_pattern = r'\+(?:[0-9] ?){6,14}[0-9]'
    match = re.search(intl_pattern, text)
    return match.group(0) if match else None

def extract_degree(text: str) -> Optional[str]:
    normalized_text = normalize_for_matching(text)
    
    # Hierarchy of degrees to look for
    degrees = {
        "doctorat": "Doctorat",
        "phd": "Doctorat",
        "ingenieur": "Ingenieur",
        "engineer": "Ingenieur",
        "master": "Master",
        "magistere": "Master",
        "mba": "Master",
        "licence": "Licence",
        "bachelor": "Bachelor",
    }
    
    priority_order = ["doctorat", "phd", "ingenieur", "engineer", "master", "magistere", "mba", "bachelor", "licence"]
    
    for key in priority_order:
        if key in normalized_text:
            return degrees[key]
            
    return None

def extract_name(text: str, email: str = None) -> Dict[str, Optional[str]]:
    lines = text.split('\n')
    candidates = []
    
    for line in lines[:20]:
        line = line.strip()
        if not line:
            continue
            
        if email and email in line:
            pass
            
        words = line.split()
        if 2 <= len(words) <= 3:
            if all(w.replace('-', '').isalpha() for w in words):
                 first_word_lower = words[0].lower()
                 if first_word_lower in ['cv', 'curriculum', 'resume', 'profile', 'contact', 'infos', 'informations']:
                     continue
                     
                 candidates.append(line)
    
    if candidates:
        full_name = candidates[0]
        parts = full_name.split()
        if len(parts) >= 2:
            return {"first_name": parts[0], "last_name": " ".join(parts[1:])}
            
    return {"first_name": None, "last_name": None}

def extract_cv_data(text: str) -> Dict[str, Optional[str]]:
    cleaned = clean_text(text)
    
    email = extract_email(cleaned)
    phone = extract_phone(cleaned)
    degree = extract_degree(cleaned)
    name_info = extract_name(cleaned, email)
    
    return {
        "first_name": name_info["first_name"],
        "last_name": name_info["last_name"],
        "email": email,
        "phone": phone,
        "degree": degree
    }
