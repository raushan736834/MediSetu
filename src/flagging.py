"""
Flagging module for detecting abnormal test values.
Uses deterministic rule-based logic to avoid hallucination.
"""
from src.utils import parse_numeric_value, parse_range


def flag_test_value(value_str, normal_range_str):
    """
    Compare test value with normal range and assign flag.
    
    Args:
        value_str: String representation of the test value
        normal_range_str: String representation of normal range
        
    Returns:
        One of: "LOW", "HIGH", "NORMAL", "UNKNOWN"
    """
    # Parse the numeric value
    value = parse_numeric_value(value_str)
    if value is None:
        return "UNKNOWN"
    
    # Parse the normal range
    min_val, max_val = parse_range(normal_range_str)
    
    # If we can't parse the range, return UNKNOWN
    if min_val is None and max_val is None:
        return "UNKNOWN"
    
    # Compare with range
    if min_val is not None and max_val is not None:
        # Range is "X-Y"
        if value < min_val:
            return "LOW"
        elif value > max_val:
            return "HIGH"
        else:
            return "NORMAL"
    elif max_val is not None:
        # Range is "Below X"
        if value > max_val:
            return "HIGH"
        else:
            return "NORMAL"
    elif min_val is not None:
        # Range is "Above X"
        if value < min_val:
            return "LOW"
        else:
            return "NORMAL"
    
    return "UNKNOWN"


def get_abnormal_findings(test_values):
    """
    Filter test values to return only abnormal findings.
    
    Args:
        test_values: List of test dictionaries with flag field
        
    Returns:
        List of abnormal test dictionaries
    """
    abnormal = []
    
    for test in test_values:
        if test.get("flag") in ["LOW", "HIGH"]:
            abnormal.append({
                "test_name": test["test_name"],
                "value": test["value"],
                "unit": test["unit"],
                "normal_range": test["normal_range"],
                "flag": test["flag"]
            })
    
    return abnormal


def add_flags_to_tests(test_values):
    """
    Add flag field to each test based on its value and normal range.
    
    Args:
        test_values: List of test dictionaries
        
    Returns:
        Modified list with flag field added to each test
    """
    for test in test_values:
        value_str = test.get("value", "")
        normal_range = test.get("normal_range", "UNKNOWN")
        test["flag"] = flag_test_value(value_str, normal_range)
    
    return test_values
