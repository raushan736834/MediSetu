"""
Main pipeline orchestrator for medical report parsing.

Usage:
    python main.py <input_folder> <output_folder>
    
Example:
    python main.py sample_reports outputs
"""
import os
import sys
from src.utils import read_text, save_json, save_text, extract_report_id
from src.preprocessing import clean_report_text
from src.extraction import (
    extract_patient_info, 
    extract_report_metadata, 
    extract_test_values,
    calculate_confidence_score
)
from src.flagging import add_flags_to_tests, get_abnormal_findings
from src.summary import generate_summary
from src.issues import generate_issues_explanation


def validate_folder_paths(input_folder, output_folder):
    """Validate that input folder exists and output folder can be created."""
    if not os.path.exists(input_folder):
        print(f"Error: Input folder '{input_folder}' does not exist.")
        return False
    
    if not os.path.isdir(input_folder):
        print(f"Error: '{input_folder}' is not a directory.")
        return False
    
    # Create output folder if it doesn't exist
    try:
        os.makedirs(output_folder, exist_ok=True)
    except Exception as e:
        print(f"Error: Could not create output folder '{output_folder}': {e}")
        return False
    
    return True


def get_report_files(input_folder):
    """Get all .txt files from input folder."""
    report_files = []
    try:
        for filename in os.listdir(input_folder):
            if filename.endswith('.txt'):
                filepath = os.path.join(input_folder, filename)
                report_files.append(filepath)
    except Exception as e:
        print(f"Error reading input folder: {e}")
        return []
    
    return report_files


def process_single_report(report_path, output_folder):
    """
    Process a single medical report through the entire pipeline.
    
    Steps:
    1. Read and preprocess the report
    2. Extract structured data
    3. Flag abnormal values
    4. Generate patient summary
    5. Generate issues explanation
    6. Save all outputs
    """
    try:
        # Extract report ID from filename
        report_id = extract_report_id(report_path)
        print(f"\nProcessing: {report_id}")
        print("-" * 60)
        
        # Step 1: Read and clean the report
        print("  → Reading and cleaning report...")
        raw_text = read_text(report_path)
        cleaned_text = clean_report_text(raw_text)
        
        # Step 2: Extract structured information
        print("  → Extracting patient information...")
        patient_info = extract_patient_info(cleaned_text)
        
        print("  → Extracting report metadata...")
        report_metadata = extract_report_metadata(cleaned_text)
        
        print("  → Extracting test values...")
        test_values = extract_test_values(cleaned_text)
        
        # Step 3: Flag abnormal values
        print("  → Flagging abnormal values...")
        test_values = add_flags_to_tests(test_values)
        abnormal_findings = get_abnormal_findings(test_values)
        
        # Calculate confidence score
        confidence_score = calculate_confidence_score(patient_info, report_metadata, test_values)
        
        # Step 4: Build JSON output
        print("  → Building structured JSON output...")
        output_json = {
            "report_id": report_id,
            "patient_info": patient_info,
            "report_metadata": report_metadata,
            "test_values": test_values,
            "abnormal_findings": abnormal_findings,
            "confidence_score": confidence_score
        }
        
        # Step 5: Generate patient-friendly summary
        print("  → Generating patient-friendly summary...")
        summary_text = generate_summary(report_id, patient_info, test_values, abnormal_findings)
        
        # Step 6: Generate issues explanation
        print("  → Generating issues explanation...")
        issues_text = generate_issues_explanation(abnormal_findings)
        
        # Step 7: Save all outputs
        print("  → Saving outputs...")
        report_output_folder = os.path.join(output_folder, report_id)
        os.makedirs(report_output_folder, exist_ok=True)
        
        # Save files with proper naming convention
        json_path = os.path.join(report_output_folder, f"output_{report_id.split('_')[-1]}.json")
        summary_path = os.path.join(report_output_folder, f"summary_{report_id.split('_')[-1]}.txt")
        issues_path = os.path.join(report_output_folder, f"issues_{report_id.split('_')[-1]}.txt")
        
        save_json(output_json, json_path)
        save_text(summary_text, summary_path)
        save_text(issues_text, issues_path)
        
        print(f"  ✓ Successfully processed {report_id}")
        print(f"    - JSON output: {json_path}")
        print(f"    - Summary: {summary_path}")
        print(f"    - Issues: {issues_path}")
        print(f"    - Confidence Score: {confidence_score}")
        print(f"    - Tests Found: {len(test_values)}")
        print(f"    - Abnormal Findings: {len(abnormal_findings)}")
        
        return True
        
    except Exception as e:
        print(f"  ✗ Error processing {report_path}: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Main entry point of the application."""
    print("=" * 60)
    print("MEDISETU AI MEDICAL REPORT PARSER")
    print("=" * 60)
    
    # Check command line arguments
    if len(sys.argv) != 3:
        print("\nUsage: python main.py <input_folder> <output_folder>")
        print("\nExample:")
        print("  python main.py sample_reports outputs")
        sys.exit(1)
    
    input_folder = sys.argv[1]
    output_folder = sys.argv[2]
    
    # Validate folder paths
    print(f"\nInput Folder: {input_folder}")
    print(f"Output Folder: {output_folder}")
    
    if not validate_folder_paths(input_folder, output_folder):
        sys.exit(1)
    
    # Get all report files
    report_files = get_report_files(input_folder)
    
    if not report_files:
        print(f"\nNo .txt files found in '{input_folder}'")
        sys.exit(1)
    
    print(f"\nFound {len(report_files)} report(s) to process")
    
    # Process each report
    success_count = 0
    for report_file in report_files:
        if process_single_report(report_file, output_folder):
            success_count += 1
    
    # Print summary
    print("\n" + "=" * 60)
    print("PROCESSING COMPLETE")
    print("=" * 60)
    print(f"Successfully processed: {success_count}/{len(report_files)} reports")
    print(f"Outputs saved to: {output_folder}")
    print("=" * 60)


if __name__ == "__main__":
    main()
