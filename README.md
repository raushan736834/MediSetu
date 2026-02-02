# Medisetu AI Medical Report Parser

A robust AI-powered pipeline for parsing medical laboratory reports and generating patient-friendly summaries with safety-first design principles.

## 🎯 Overview

This project implements a **conservative, rule-based AI pipeline** that:
- Extracts structured medical data from text reports
- Identifies abnormal test results using deterministic logic
- Generates patient-friendly summaries in simple language
- Explains possible health implications without diagnosis
- Maintains high reliability and prevents AI hallucination

## 📁 Project Structure

```
medisetu-ai-report-parser/
├── main.py                    # Main pipeline orchestrator
├── requirements.txt           # Python dependencies
├── README.md                  # This file
│
├── sample_reports/            # Sample medical reports
│   ├── report_1.txt          # CBC + Lipid + Kidney profile
│   └── report_2.txt          # Thyroid + CBC + Vitamins
│
├── outputs/                   # Generated outputs
│   ├── report_1/
│   │   ├── output_1.json     # Structured JSON data
│   │   ├── summary_1.txt     # Patient-friendly summary
│   │   └── issues_1.txt      # Possible health implications
│   └── report_2/
│       └── ...
│
└── src/                       # Core processing modules
    ├── preprocessing.py       # Text cleaning & OCR error correction
    ├── extraction.py          # Information extraction
    ├── flagging.py           # Abnormal value detection
    ├── summary.py            # Summary generation
    ├── issues.py             # Health implications explanation
    └── utils.py              # Helper functions
```

## 🚀 Quick Start

### Installation

```bash
# Clone or extract the project
cd medisetu-ai-report-parser

# Install dependencies
pip install -r requirements.txt
```

### Usage

```bash
python main.py <input_folder> <output_folder>
```

**Example:**
```bash
python main.py sample_reports outputs
```

This will:
1. Process all `.txt` files in `sample_reports/`
2. Generate outputs for each report in `outputs/`
3. Display processing progress and statistics

## 🏗 Architecture & Pipeline

### 1. Input Handling (`main.py`)
- Validates folder paths
- Reads all `.txt` report files
- Orchestrates the entire processing pipeline
- Handles errors gracefully

### 2. Preprocessing (`preprocessing.py`)
**Purpose:** Clean noisy OCR text and normalize data

**Operations:**
- Fix common OCR errors:
  - `O` → `0` (zero)
  - `l` → `1` (one)
  - `2O26` → `2026`
- Normalize units: `mg/dI` → `mg/dL`
- Remove extra whitespace
- Standardize line breaks

**Why this matters:** Medical reports often come from scanned documents with OCR errors. Cleaning ensures accurate extraction.

### 3. Information Extraction (`extraction.py`)
**Purpose:** Extract structured data using regex patterns

**Extracts:**
- **Patient Info:** Name, Age, Gender
- **Report Metadata:** Report type, Date, Lab name
- **Test Values:** Test name, Value, Unit, Normal range

**Methodology:**
- Pattern matching with regular expressions
- Fallback to empty strings for missing data
- No guessing or AI inference

**Confidence Scoring:**
- Calculates 0.0-1.0 score based on data completeness
- Higher score = more extracted fields
- Provides transparency about extraction quality

### 4. Abnormal Flagging (`flagging.py`)
**Purpose:** Identify abnormal test values using deterministic rules

**Logic:**
```python
if value < normal_range_min:
    flag = "LOW"
elif value > normal_range_max:
    flag = "HIGH"
else:
    flag = "NORMAL"
```

**Flags:**
- `LOW` - Below normal range
- `HIGH` - Above normal range
- `NORMAL` - Within normal range
- `UNKNOWN` - Cannot determine (missing data)

**Why deterministic?** Prevents hallucination by using only mathematical comparisons, no AI inference.

### 5. Patient-Friendly Summary (`summary.py`)
**Purpose:** Translate medical jargon into simple language

**Required Sections:**
1. **What this report is** - Overview of tests
2. **What is normal** - List of normal results
3. **What is not normal** - List of abnormal results with explanations
4. **What you should do next** - 3 actionable steps
5. **Safety Disclaimer** - Clear non-diagnosis warning

**Writing Principles:**
- Simple, clear language
- No medical jargon
- Encouraging tone
- Always recommends doctor consultation

### 6. Possible Issues Explanation (`issues.py`)
**Purpose:** Explain health implications safely

**Features:**
- Knowledge base of common test interpretations
- Uses probability language:
  - "may indicate"
  - "can be due to"
  - "might suggest"
- Max 6 explanations per test
- **Never diagnoses or prescribes medication**

**Example:**
```
• Hemoglobin is LOW
  → May indicate anemia (low iron in blood)
  → Can be due to nutritional deficiencies
  → Might suggest chronic disease or blood loss
```

## 🛡 Reliability & Hallucination Prevention

### Why Healthcare AI Must Be Conservative

Medical misinformation can be dangerous. This pipeline uses multiple strategies to ensure reliability:

### 1. **Rule-Based Extraction**
- Uses regex patterns instead of AI inference
- Falls back to "UNKNOWN" when uncertain
- Never guesses or fabricates data

### 2. **Deterministic Flagging**
- Pure mathematical comparisons
- No probabilistic models
- Transparent and auditable logic

### 3. **Confidence Scoring**
- Quantifies extraction quality (0.0-1.0)
- Helps users assess reliability
- Based on data completeness

### 4. **Conservative Language**
- Always uses probability phrases
- Never makes definitive diagnoses
- Includes safety disclaimers

### 5. **Fallback Mechanisms**
```python
# Example: Safe handling of missing data
if not value:
    return "UNKNOWN"  # Don't guess
```

### 6. **Structured Output Schema**
- Enforces consistent JSON format
- Prevents unstructured hallucinations
- Easy to validate

### 7. **Multiple Safety Disclaimers**
Every output includes:
- "This is NOT a diagnosis"
- "Consult a qualified doctor"
- Multiple reminder points

## 📋 Output Format

### 1. JSON Output (`output_X.json`)

```json
{
  "report_id": "report_1",
  "patient_info": {
    "name": "Rajesh Kumar",
    "age": "45",
    "gender": "Male"
  },
  "report_metadata": {
    "report_type": "CBC + Lipid Profile",
    "date": "15/01/2026",
    "lab_name": "MediLab Diagnostics"
  },
  "test_values": [
    {
      "test_name": "Hemoglobin",
      "value": "12.5",
      "unit": "g/dL",
      "normal_range": "13.5-17.5 g/dL",
      "flag": "LOW"
    }
  ],
  "abnormal_findings": [...],
  "confidence_score": 0.95
}
```

### 2. Patient Summary (`summary_X.txt`)
- Clear, friendly language
- Organized into 5 sections
- Actionable next steps
- Safety disclaimers

### 3. Issues Explanation (`issues_X.txt`)
- Possible causes for abnormal results
- Probability-based language
- 6-8 bullet points per finding
- Strong disclaimer

## 📊 Sample Reports

### Report 1: Comprehensive Blood Test
- **Tests:** CBC, Lipid Profile, Kidney Function, Blood Sugar
- **Findings:** Multiple abnormalities including cholesterol and glucose
- **Demonstrates:** Complex multi-panel report parsing

### Report 2: Thyroid & Vitamins
- **Tests:** Thyroid Panel (TSH, T3, T4), CBC, Vitamin D & B12
- **Special:** Contains OCR errors to test preprocessing
- **Demonstrates:** OCR error correction and vitamin analysis

## 🔍 Testing & Validation

### What We Test
1. ✅ JSON schema consistency
2. ✅ Summary format compliance
3. ✅ Safety language presence
4. ✅ OCR error correction
5. ✅ Abnormal flagging accuracy
6. ✅ Confidence score calculation

### How to Validate

```bash
# Run pipeline on sample reports
python main.py sample_reports outputs

# Check outputs
# 1. Verify JSON is well-formed
# 2. Ensure summaries have 5 sections
# 3. Confirm safety disclaimers present
# 4. Review abnormal flags for accuracy
```

## ⚠️ Limitations & Future Improvements

### Current Limitations
1. **Pattern-Based Extraction:** May miss unusual report formats
2. **English Only:** Designed for English reports
3. **Limited Test Database:** Knowledge base covers common tests only
4. **No Multi-Page Support:** Expects single-file reports
5. **No Image Processing:** Requires pre-extracted text

### Potential Improvements

#### 1. Hybrid Extraction (Regex + LLM)
```python
# Use LLM as fallback when regex fails
if not extracted_data:
    extracted_data = llm_extract(text, schema)
```

#### 2. Unit Normalization Table
```python
UNIT_MAPPINGS = {
    "mg/dI": "mg/dL",
    "ug/dL": "μg/dL",
    # ... more mappings
}
```

#### 3. Comprehensive Logging
```python
import logging
logger.info(f"Processed {report_id}, confidence: {score}")
```

#### 4. Evaluation Metrics
- Precision/Recall for extraction
- Accuracy for flagging
- User satisfaction surveys

#### 5. Multi-Language Support
- Translation of summaries
- Language-specific regex patterns

#### 6. LLM Integration (Optional)
- Use GPT-4 for natural summary generation
- Strict schema enforcement
- Fact-checking against extracted data

## 🔧 Development Guidelines

### Adding New Test Types

1. **Update `issues.py` knowledge base:**
```python
elif "new_test" in test_name:
    if flag == "HIGH":
        explanations = [
            "May indicate ...",
            "Can be due to ..."
        ]
```

2. **Update extraction patterns in `extraction.py`** if needed

3. **Test with sample reports**

### Maintaining Reliability
- ✅ Always prefer deterministic logic
- ✅ Never guess or hallucinate data
- ✅ Include safety disclaimers
- ✅ Test thoroughly
- ✅ Document assumptions

## 📝 License & Usage

This project is designed for educational and demonstration purposes as part of the Medisetu AI Intern assignment.

**Medical Disclaimer:** This tool is NOT intended for actual medical diagnosis or treatment. Always consult qualified healthcare professionals.

## 🙋 Support

For questions or issues:
1. Check sample reports for format examples
2. Review code comments in `src/` modules
3. Validate JSON schema compliance
4. Check console output for error messages

---

**Built with safety and reliability as top priorities** 🏥✨
