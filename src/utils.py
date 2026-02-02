"""
Utility functions for the medical report parser.
"""
import re
import json
import os


def save_json(data, filepath):
    """Save dictionary data as JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def save_text(text, filepath):
    """Save text to a file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(text)


def read_text(filepath):
    """Read text from a file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def extract_report_id(filename):
    """Extract report ID from filename."""
    basename = os.path.basename(filename)
    return os.path.splitext(basename)[0]


def parse_numeric_value(value_str):
    """
    Parse numeric value from string, handling commas and ranges.
    Returns float or None if parsing fails.
    """
    if not value_str:
        return None
    
    # Remove commas
    value_str = value_str.replace(',', '')
    
    # Extract first number found
    match = re.search(r'(\d+\.?\d*)', value_str)
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return None
    return None


def parse_range(range_str):
    """
    Parse normal range string to extract min and max values.
    Returns (min, max) tuple or (None, None) if parsing fails.
    
    Examples:
    - "13.5-17.5" -> (13.5, 17.5)
    - "Below 200" -> (None, 200)
    - "Above 40" -> (40, None)
    """
    if not range_str or range_str == "UNKNOWN":
        return (None, None)
    
    range_str = range_str.strip()
    
    # Check for "Below X" or "Less than X"
    below_match = re.search(r'(?:below|less than|<)\s*(\d+\.?\d*)', range_str, re.IGNORECASE)
    if below_match:
        return (None, float(below_match.group(1)))
    
    # Check for "Above X" or "Greater than X"
    above_match = re.search(r'(?:above|greater than|>)\s*(\d+\.?\d*)', range_str, re.IGNORECASE)
    if above_match:
        return (float(above_match.group(1)), None)
    
    # Check for "X-Y" range
    range_match = re.search(r'(\d+\.?\d*)\s*-\s*(\d+\.?\d*)', range_str)
    if range_match:
        return (float(range_match.group(1)), float(range_match.group(2)))
    
    return (None, None)
