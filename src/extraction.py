"""
Extraction module for parsing structured data from medical reports.
"""
import re
from datetime import datetime


def extract_patient_info(text):
    """
    Extract patient information from report text.
    
    Returns:
        Dictionary with name, age, gender
    """
    patient_info = {
        "name": "",
        "age": "",
        "gender": ""
    }
    
    # Extract name
    name_match = re.search(r'Patient Name:\s*([^\n]+)', text, re.IGNORECASE)
    if name_match:
        patient_info["name"] = name_match.group(1).strip()
    
    # Extract age
    age_match = re.search(r'Age:\s*(\d+)\s*(?:years?|yrs?)?', text, re.IGNORECASE)
    if age_match:
        patient_info["age"] = age_match.group(1)
    
    # Extract gender
    gender_match = re.search(r'Gender:\s*(Male|Female|Other|M|F)', text, re.IGNORECASE)
    if gender_match:
        gender = gender_match.group(1).strip().lower()
        if gender in ['male', 'm']:
            patient_info["gender"] = "Male"
        elif gender in ['female', 'f']:
            patient_info["gender"] = "Female"
        else:
            patient_info["gender"] = gender_match.group(1).strip()
    
    return patient_info


def extract_report_metadata(text):
    """
    Extract report metadata (type, date, lab name).
    
    Returns:
        Dictionary with report_type, date, lab_name
    """
    metadata = {
        "report_type": "",
        "date": "",
        "lab_name": ""
    }
    
    # Extract lab name
    lab_match = re.search(r'Lab Name:\s*([^\n]+)', text, re.IGNORECASE)
    if lab_match:
        metadata["lab_name"] = lab_match.group(1).strip()
    
    # Extract date
    date_match = re.search(r'(?:Report Date|Date):\s*(\d{1,2}/\d{1,2}/\d{4})', text, re.IGNORECASE)
    if date_match:
        metadata["date"] = date_match.group(1)
    
    # Infer report type from content
    text_upper = text.upper()
    if 'CBC' in text_upper or 'COMPLETE BLOOD COUNT' in text_upper:
        metadata["report_type"] = "CBC (Complete Blood Count)"
    if 'LIPID' in text_upper:
        if metadata["report_type"]:
            metadata["report_type"] += " + Lipid Profile"
        else:
            metadata["report_type"] = "Lipid Profile"
    if 'THYROID' in text_upper:
        if metadata["report_type"]:
            metadata["report_type"] += " + Thyroid Panel"
        else:
            metadata["report_type"] = "Thyroid Panel"
    if 'KIDNEY' in text_upper:
        if metadata["report_type"]:
            metadata["report_type"] += " + Kidney Function"
        else:
            metadata["report_type"] = "Kidney Function Test"
    
    if not metadata["report_type"]:
        metadata["report_type"] = "General Medical Report"
    
    return metadata


def extract_test_values(text):
    """
    Extract all test values with their units and normal ranges.
    
    Returns:
        List of dictionaries, each containing:
        - test_name
        - value
        - unit
        - normal_range
    """
    test_values = []
    
    # Pattern to match test lines:
    # Test Name:     Value Unit     (Normal Range: X-Y Unit)
    pattern = r'([A-Za-z0-9\s\-]+?):\s+([\d,\.]+)\s+([^\(\n]+?)\s*\(Normal Range:\s*([^\)]+)\)'
    
    matches = re.finditer(pattern, text)
    
    for match in matches:
        test_name = match.group(1).strip()
        value = match.group(2).strip()
        unit = match.group(3).strip()
        normal_range = match.group(4).strip()
        
        # Clean up test name
        test_name = ' '.join(test_name.split())
        
        test_values.append({
            "test_name": test_name,
            "value": value,
            "unit": unit,
            "normal_range": normal_range
        })
    
    return test_values


def calculate_confidence_score(patient_info, metadata, test_values):
    """
    Calculate confidence score based on extracted data completeness.
    
    Score is between 0.0 and 1.0.
    """
    score = 0.0
    
    # Patient info (0.2 points)
    if patient_info.get("name"):
        score += 0.1
    if patient_info.get("age"):
        score += 0.05
    if patient_info.get("gender"):
        score += 0.05
    
    # Metadata (0.2 points)
    if metadata.get("lab_name"):
        score += 0.1
    if metadata.get("date"):
        score += 0.05
    if metadata.get("report_type"):
        score += 0.05
    
    # Test values (0.6 points)
    if test_values:
        # Base score for having tests
        score += 0.2
        
        # Additional score based on completeness of test data
        complete_tests = sum(1 for t in test_values if t.get("value") and t.get("unit") and t.get("normal_range"))
        if test_values:
            score += 0.4 * (complete_tests / len(test_values))
    
    return round(min(score, 1.0), 2)
