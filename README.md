# Automated Invoice Data Extractor

## Project Overview

This project extracts structured invoice information from PDF invoices using Python, pdfplumber, and Google Gemini.

The pipeline:

PDF Invoice → Text Extraction → Text Cleaning → LLM Processing → JSON Output

---

## Features

- Extracts text from PDF invoices
- Cleans and preprocesses invoice text
- Uses Google Gemini to identify invoice fields
- Returns structured JSON output
- Handles missing fields using null values
- Processes multiple invoices automatically

---

## Technologies Used

- Python
- pdfplumber
- Google Gemini API
- python-dotenv
- JSON

---

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd invoice-extractor-genai
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Setup

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Folder Structure

```text
invoice-extractor-genai/
├── invoice_extractor.py
├── README.md
├── requirements.txt
├── invoices/
│   ├── invoice_1.pdf
│   ├── invoice_2.pdf
│   └── invoice_3.pdf
└── outputs/
    ├── output_invoice_1.json
    ├── output_invoice_2.json
    └── output_invoice_3.json
```

---

## How to Run

Run:

```bash
python invoice_extractor.py
```

The script will:

1. Read all PDFs from the invoices folder
2. Extract invoice information
3. Generate structured JSON
4. Save outputs in the outputs folder

---

## Sample Output

```json
{
    "invoice_number": "1234",
    "invoice_date": "1/01/2036",
    "due_date": null,
    "billed_by": "Invoice Fly",
    "billed_to": "SAM ALTMAN",
    "subtotal": 1250.0,
    "discount": 0.0,
    "tax_or_gst": 262.0,
    "total_amount": 1512.0,
    "currency": "$"
}
```

---

## Tested Invoice Types

1. Business Invoice
2. Service Invoice
3. Retail Invoice

---

## Author

Faraz