#!/usr/bin/env python3
"""
Simple test script to verify patient creation works.
"""
import requests
import json

def test_patient_creation():
    """Test creating a patient via the API."""
    url = "http://localhost:8000/api/v1/patients/"
    
    test_patient = {
        "first_name": "John",
        "last_name": "Doe", 
        "date_of_birth": "1980-05-15",
        "sex": "M",
        "country": "USA",
        "city": "New York",
        "email": "john.doe@example.com",
        "phone": "+1234567890"
    }
    
    try:
        response = requests.post(url, json=test_patient)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        
        if response.status_code == 200:
            print("✅ Patient creation SUCCESS!")
        else:
            print("❌ Patient creation FAILED!")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_patient_creation()
