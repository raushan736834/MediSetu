"""
Preprocessing module for cleaning and normalizing medical report text.
Handles OCR errors and inconsistencies.
"""
import re


def clean_report_text(text):
    """
    Clean and normalize medical report text.
    
    Args:
        text: Raw report text
        
    Returns:
        Cleaned text string
    """
    # Remove extra whitespace and normalize line breaks
    text = re.sub(r'\n\s*\n', '\n\n', text)  # Normalize multiple blank lines
    text = re.sub(r'[ \t]+', ' ', text)  # Normalize spaces
    
    # Fix common OCR errors
    text = fix_ocr_errors(text)
    
    # Normalize units
    text = normalize_units(text)
    
    return text.strip()


def fix_ocr_errors(text):
    """
    Fix common OCR errors in medical reports.
    
    Common errors:
    - O (capital O) mistaken for 0 (zero)
    - l (lowercase L) mistaken for 1 (one)
    - I (capital I) mistaken for 1 (one)
    """
    # Fix date patterns: O1/2O26 -> 01/2026
    text = re.sub(r'(\d+)/O(\d)', r'\1/0\2', text)  # Fix /O -> /0
    text = re.sub(r'(\d+)/(\d+)/2O(\d{2})', r'\1/\2/20\3', text)  # Fix 2O -> 20
    
    # Fix numeric values with O instead of 0
    # Look for patterns like "O.9" or "O," or "8OO"
    text = re.sub(r'\bO\.(\d)', r'0.\1', text)  # O.9 -> 0.9
    text = re.sub(r'(\d)O(\d)', r'\g<1>0\2', text)  # 8OO -> 800
    text = re.sub(r'O,(\d)', r'0,\1', text)  # O,000 -> 0,000
    
    # Fix lowercase l to 1 in numeric contexts
    text = re.sub(r'\bl(\d)', r'1\g<1>', text)  # l8 -> 18
    text = re.sub(r'(\d)l(\d)', r'\g<1>1\2', text)  # 1l5 -> 115
    
    # Fix capital I to 1 in numeric contexts  
    text = re.sub(r'\bI(\d)', r'1\g<1>', text)  # I8 -> 18
    
    return text


def normalize_units(text):
    """
    Normalize unit representations.
    
    Examples:
    - mg/dI -> mg/dL
    - ug/dL -> μg/dL
    """
    # Fix dI -> dL
    text = re.sub(r'mg/dI\b', 'mg/dL', text)
    text = re.sub(r'g/dI\b', 'g/dL', text)
    
    # Normalize micro symbol
    text = re.sub(r'\bug/dL', 'μg/dL', text)
    text = re.sub(r'\buIU/mL', 'μIU/mL', text)
    
    return text


def extract_sections(text):
    """
    Split report into logical sections based on headers.
    
    Returns:
        Dictionary mapping section names to content
    """
    sections = {}
    current_section = "header"
    current_content = []
    
    lines = text.split('\n')
    
    for line in lines:
        # Check if line is a section header (all caps, short, ends with optional separator)
        if line.strip() and (
            line.strip().isupper() or 
            re.match(r'^[A-Z\s-]+$', line.strip())
        ) and len(line.strip().split()) <= 5 and not re.search(r'\d', line):
            # Save previous section
            if current_content:
                sections[current_section] = '\n'.join(current_content).strip()
            # Start new section
            current_section = line.strip().lower().replace(' ', '_')
            current_content = []
        else:
            current_content.append(line)
    
    # Save last section
    if current_content:
        sections[current_section] = '\n'.join(current_content).strip()
    
    return sections
