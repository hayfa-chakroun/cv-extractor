import pytest
from services.extractor import extract_email, extract_phone, extract_degree

def test_email():
    text = "Contact: test@example.com"
    assert extract_email(text) == "test@example.com"

def test_phone():
    text = "Tel: +33 6 12 34 56 78"
    assert extract_phone(text) == "+33 6 12 34 56 78"

def test_degree():
    text = "Diplôme: Ingénieur Informatique"
    assert extract_degree(text) == "Ingénieur informatique"