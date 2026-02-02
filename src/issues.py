"""
Issues explanation module for describing possible health implications.
Uses conservative, probability-based language to avoid diagnosis.
"""


def generate_issues_explanation(abnormal_findings):
    """
    Generate explanation of possible issues based on abnormal findings.
    
    Uses careful language:
    - "may indicate"
    - "can be due to"
    - "might suggest"
    
    Args:
        abnormal_findings: List of abnormal test dictionaries
        
    Returns:
        Formatted explanation text
    """
    if not abnormal_findings:
        return generate_no_issues_message()
    
    explanation_parts = []
    
    # Header
    explanation_parts.append("=" * 60)
    explanation_parts.append("WHAT MIGHT BE WRONG (POSSIBLE CAUSES)")
    explanation_parts.append("=" * 60)
    explanation_parts.append("")
    explanation_parts.append("Based on your abnormal test results, here are some possible")
    explanation_parts.append("explanations. Remember: only a doctor can make a diagnosis.")
    explanation_parts.append("")
    
    # Analyze each abnormal finding
    for finding in abnormal_findings:
        test_name = finding["test_name"].lower()
        flag = finding["flag"]
        
        explanation_parts.append(f"• {finding['test_name']} is {flag}")
        explanation_parts.append("")
        
        # Get possible explanations based on test name and flag
        explanations = get_explanations_for_test(test_name, flag)
        for exp in explanations:
            explanation_parts.append(f"  → {exp}")
        explanation_parts.append("")
    
    # Safety disclaimer
    explanation_parts.append("-" * 60)
    explanation_parts.append("⚠️  CRITICAL: THIS IS NOT A DIAGNOSIS")
    explanation_parts.append("")
    explanation_parts.append("The information above represents possible causes only.")
    explanation_parts.append("Many factors can affect test results, including:")
    explanation_parts.append("  • Diet and hydration")
    explanation_parts.append("  • Medications you're taking")
    explanation_parts.append("  • Time of day the test was taken")
    explanation_parts.append("  • Recent physical activity")
    explanation_parts.append("  • Other underlying conditions")
    explanation_parts.append("")
    explanation_parts.append("→ Please consult a qualified doctor for proper diagnosis")
    explanation_parts.append("  and treatment recommendations.")
    explanation_parts.append("")
    explanation_parts.append("=" * 60)
    
    return '\n'.join(explanation_parts)


def generate_no_issues_message():
    """Generate message when all tests are normal."""
    return """=" * 60
WHAT MIGHT BE WRONG (POSSIBLE CAUSES)
=" * 60

Great news! All your test results are within normal ranges.

This generally indicates good health, but remember:
  • Normal results don't rule out all health conditions
  • Some conditions may not show up in blood tests
  • Regular check-ups are still important

→ Continue to maintain a healthy lifestyle and schedule regular
  check-ups with your doctor.

=" * 60
"""


def get_explanations_for_test(test_name, flag):
    """
    Get possible explanations for abnormal test results.
    
    Uses knowledge base of common test interpretations.
    Returns list of explanation strings.
    """
    explanations = []
    
    # Hemoglobin
    if "hemoglobin" in test_name:
        if flag == "LOW":
            explanations = [
                "May indicate anemia (low iron in blood)",
                "Can be due to nutritional deficiencies (iron, vitamin B12, folate)",
                "Might suggest chronic disease or blood loss",
                "Could be related to kidney problems"
            ]
        else:  # HIGH
            explanations = [
                "May indicate dehydration",
                "Can be due to living at high altitudes",
                "Might suggest lung or heart conditions",
                "Could be related to smoking or certain medications"
            ]
    
    # White Blood Cell Count
    elif "wbc" in test_name or "white blood" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate an infection in your body",
                "Can be due to inflammation or stress",
                "Might suggest an immune system response",
                "Could be related to certain medications or allergies"
            ]
        else:  # LOW
            explanations = [
                "May indicate a weakened immune system",
                "Can be due to certain medications or treatments",
                "Might suggest bone marrow problems",
                "Could be related to viral infections"
            ]
    
    # Cholesterol (Total)
    elif "total cholesterol" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate increased risk of heart disease",
                "Can be due to diet high in saturated fats",
                "Might suggest genetic factors (familial hypercholesterolemia)",
                "Could be related to lack of physical activity or obesity"
            ]
        else:  # LOW
            explanations = [
                "Usually not a concern",
                "May indicate malnutrition in rare cases",
                "Could be related to certain medical conditions"
            ]
    
    # LDL Cholesterol
    elif "ldl" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate increased risk of heart disease and stroke",
                "Can be due to unhealthy diet and lifestyle",
                "Might suggest genetic predisposition",
                "Could be related to diabetes or thyroid problems"
            ]
    
    # HDL Cholesterol
    elif "hdl" in test_name:
        if flag == "LOW":
            explanations = [
                "May indicate increased heart disease risk",
                "Can be due to lack of physical activity",
                "Might suggest poor diet or obesity",
                "Could be related to smoking or diabetes"
            ]
        else:  # HIGH
            explanations = [
                "This is generally good - HDL is 'good cholesterol'",
                "High levels are usually protective against heart disease"
            ]
    
    # Triglycerides
    elif "triglyceride" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate increased risk of heart disease",
                "Can be due to obesity or high sugar/alcohol intake",
                "Might suggest diabetes or metabolic syndrome",
                "Could be related to kidney or thyroid problems"
            ]
    
    # Blood Urea/Creatinine (Kidney function)
    elif "urea" in test_name or "creatinine" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate reduced kidney function",
                "Can be due to dehydration",
                "Might suggest high protein diet",
                "Could be related to certain medications or kidney disease"
            ]
        else:  # LOW
            explanations = [
                "Usually not a major concern",
                "May indicate low protein intake",
                "Could be related to liver problems in some cases"
            ]
    
    # Blood Glucose
    elif "glucose" in test_name or "sugar" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate diabetes or prediabetes",
                "Can be due to recent meal or stress",
                "Might suggest insulin resistance",
                "Could be related to certain medications or hormonal issues"
            ]
        else:  # LOW
            explanations = [
                "May indicate hypoglycemia (low blood sugar)",
                "Can be due to excessive fasting",
                "Might suggest medication effects (especially diabetes medications)",
                "Could be related to hormonal imbalances"
            ]
    
    # TSH (Thyroid)
    elif "tsh" in test_name:
        if flag == "HIGH":
            explanations = [
                "May indicate hypothyroidism (underactive thyroid)",
                "Can be due to thyroid gland problems",
                "Might suggest autoimmune thyroid disease",
                "Could be related to iodine deficiency"
            ]
        else:  # LOW
            explanations = [
                "May indicate hyperthyroidism (overactive thyroid)",
                "Can be due to thyroid nodules or inflammation",
                "Might suggest excessive thyroid medication",
                "Could be related to autoimmune conditions"
            ]
    
    # T3/T4 (Thyroid hormones)
    elif "t3" in test_name or "t4" in test_name:
        if flag == "LOW":
            explanations = [
                "May indicate hypothyroidism",
                "Can be due to thyroid gland dysfunction",
                "Might suggest iodine deficiency",
                "Could be related to certain medications"
            ]
        else:  # HIGH
            explanations = [
                "May indicate hyperthyroidism",
                "Can be due to thyroid inflammation",
                "Might suggest excessive thyroid medication",
                "Could be related to thyroid nodules"
            ]
    
    # Vitamin D
    elif "vitamin d" in test_name:
        if flag == "LOW":
            explanations = [
                "May indicate insufficient sun exposure",
                "Can be due to dietary deficiency",
                "Might suggest absorption problems",
                "Could be related to obesity or kidney/liver disease"
            ]
    
    # Vitamin B12
    elif "vitamin b12" in test_name or "b12" in test_name:
        if flag == "LOW":
            explanations = [
                "May indicate dietary deficiency (especially in vegetarians)",
                "Can be due to absorption problems",
                "Might suggest pernicious anemia",
                "Could be related to certain medications or stomach conditions"
            ]
    
    # Generic fallback
    if not explanations:
        if flag == "HIGH":
            explanations = [
                "May indicate various health conditions",
                "Can be due to lifestyle factors",
                "Might suggest need for further testing",
                "Could be related to medications or other health conditions"
            ]
        else:  # LOW
            explanations = [
                "May indicate nutritional deficiencies",
                "Can be due to various medical conditions",
                "Might suggest need for further evaluation",
                "Could be related to medications or lifestyle factors"
            ]
    
    # Limit to 6-8 explanations
    return explanations[:6]
