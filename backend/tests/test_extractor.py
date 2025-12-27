import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.extractor import extract_email, extract_phone, extract_degree, extract_name

def test_extract_email():
    text = "Contact me at sandid.aziz@gmail.com for more info."
    assert extract_email(text) == "sandid.aziz@gmail.com"
    
    text2 = "No email here."
    assert extract_email(text2) is None

def test_extract_phone():
    text = "Mon numéro est le 06 12 34 56 78."
    assert extract_phone(text) == "06 12 34 56 78"
    
    text2 = "Call +33 7 00 00 00 00 now."
    assert extract_phone(text2) == "+33 7 00 00 00 00"

def test_extract_degree():
    text = "J'ai obtenu un Master en Informatique."
    assert extract_degree(text) == "Master"
    
    text2 = "Diplômé Ingénieur des Mines."
    assert extract_degree(text2) == "Ingenieur"
    
def test_extract_name():
    text = "aziz sandid\nSoftware Engineer\nEmail: aziz@sandid.com"
    result = extract_name(text)
    assert result["first_name"] == "aziz"
    assert result["last_name"] == "sandid"
