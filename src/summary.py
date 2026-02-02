"""
Summary generation module for patient-friendly explanations.
"""


def generate_summary(report_id, patient_info, test_values, abnormal_findings):
    """
    Generate a patient-friendly summary of the medical report.
    
    Required sections:
    1. What this report is
    2. What is normal
    3. What is not normal
    4. What you should do next (3 steps)
    5. Safety Disclaimer
    
    Args:
        report_id: Report identifier
        patient_info: Dictionary with patient info
        test_values: List of all test values
        abnormal_findings: List of abnormal test values
        
    Returns:
        Formatted summary text
    """
    summary_parts = []
    
    # Header
    summary_parts.append("=" * 60)
    summary_parts.append("PATIENT-FRIENDLY MEDICAL REPORT SUMMARY")
    summary_parts.append("=" * 60)
    summary_parts.append("")
    
    # Section 1: What this report is
    summary_parts.append("1. WHAT THIS REPORT IS")
    summary_parts.append("-" * 60)
    patient_name = patient_info.get("name", "Patient")
    test_count = len(test_values)
    summary_parts.append(f"This is a medical laboratory report for {patient_name}.")
    summary_parts.append(f"It contains {test_count} different blood tests that check various ")
    summary_parts.append("aspects of your health, including blood cells, cholesterol, ")
    summary_parts.append("kidney function, and other important health markers.")
    summary_parts.append("")
    
    # Section 2: What is normal
    summary_parts.append("2. WHAT IS NORMAL")
    summary_parts.append("-" * 60)
    normal_tests = [t for t in test_values if t.get("flag") == "NORMAL"]
    if normal_tests:
        summary_parts.append(f"Good news! {len(normal_tests)} of your tests are within the normal range:")
        for test in normal_tests[:5]:  # Show first 5
            summary_parts.append(f"  • {test['test_name']}: {test['value']} {test['unit']}")
        if len(normal_tests) > 5:
            summary_parts.append(f"  ... and {len(normal_tests) - 5} more tests")
    else:
        summary_parts.append("Please consult with your doctor to review your results.")
    summary_parts.append("")
    
    # Section 3: What is not normal
    summary_parts.append("3. WHAT IS NOT NORMAL")
    summary_parts.append("-" * 60)
    if abnormal_findings:
        summary_parts.append(f"There are {len(abnormal_findings)} tests that are outside the normal range:")
        for finding in abnormal_findings:
            flag_text = "LOWER than normal" if finding["flag"] == "LOW" else "HIGHER than normal"
            summary_parts.append(f"  • {finding['test_name']}: {finding['value']} {finding['unit']}")
            summary_parts.append(f"    → This is {flag_text}")
            summary_parts.append(f"    → Normal range: {finding['normal_range']}")
            summary_parts.append("")
    else:
        summary_parts.append("All your test values are within the expected normal ranges!")
    summary_parts.append("")
    
    # Section 4: What you should do next
    summary_parts.append("4. WHAT YOU SHOULD DO NEXT")
    summary_parts.append("-" * 60)
    if abnormal_findings:
        summary_parts.append("Follow these 3 important steps:")
        summary_parts.append("")
        summary_parts.append("  Step 1: Schedule an appointment with your doctor")
        summary_parts.append("         • Bring this report with you")
        summary_parts.append("         • Do not delay - early consultation is important")
        summary_parts.append("")
        summary_parts.append("  Step 2: Prepare questions for your doctor")
        summary_parts.append("         • Ask what these results mean for your health")
        summary_parts.append("         • Discuss any symptoms you may be experiencing")
        summary_parts.append("         • Ask about next steps and treatment options")
        summary_parts.append("")
        summary_parts.append("  Step 3: Follow your doctor's advice")
        summary_parts.append("         • Your doctor may recommend lifestyle changes")
        summary_parts.append("         • You may need additional tests")
        summary_parts.append("         • Follow prescribed treatments carefully")
    else:
        summary_parts.append("Follow these 3 important steps:")
        summary_parts.append("")
        summary_parts.append("  Step 1: Share these results with your doctor")
        summary_parts.append("         • Even normal results should be reviewed")
        summary_parts.append("         • Your doctor can provide personalized advice")
        summary_parts.append("")
        summary_parts.append("  Step 2: Maintain a healthy lifestyle")
        summary_parts.append("         • Continue with healthy diet and exercise")
        summary_parts.append("         • Stay hydrated and get adequate sleep")
        summary_parts.append("")
        summary_parts.append("  Step 3: Schedule regular check-ups")
        summary_parts.append("         • Regular monitoring is key to staying healthy")
        summary_parts.append("         • Follow your doctor's recommended testing schedule")
    summary_parts.append("")
    
    # Section 5: Safety Disclaimer
    summary_parts.append("5. IMPORTANT SAFETY DISCLAIMER")
    summary_parts.append("-" * 60)
    summary_parts.append("⚠️  This summary is for informational purposes only.")
    summary_parts.append("")
    summary_parts.append("• This is NOT a medical diagnosis")
    summary_parts.append("• This is NOT medical advice")
    summary_parts.append("• Do NOT use this to treat yourself")
    summary_parts.append("• Do NOT ignore abnormal results")
    summary_parts.append("")
    summary_parts.append("→ ALWAYS consult with a qualified healthcare professional")
    summary_parts.append("  before making any medical decisions.")
    summary_parts.append("")
    summary_parts.append("=" * 60)
    
    return '\n'.join(summary_parts)
