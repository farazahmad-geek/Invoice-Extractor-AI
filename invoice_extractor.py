import pdfplumber
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

# ==========================
# LOAD ENVIRONMENT VARIABLES
# ==========================

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# ==========================
# PDF TEXT EXTRACTION
# ==========================

def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


# ==========================
# TEXT CLEANING
# ==========================

def clean_text(raw_text):

    lines = raw_text.split("\n")

    cleaned_lines = []

    for line in lines:
        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


# ==========================
# SAVE JSON FILE
# ==========================

def save_json(data, output_file):

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


# ==========================
# PROCESS ALL PDF INVOICES
# ==========================

for filename in os.listdir("invoices"):

    if filename.endswith(".pdf"):

        print(f"\nProcessing: {filename}")

        pdf_path = os.path.join(
            "invoices",
            filename
        )

        # Extract text
        raw_text = extract_text_from_pdf(
            pdf_path
        )

        # Clean text
        cleaned_text = clean_text(
            raw_text
        )

        # Prompt
        prompt = f"""
You are an invoice extraction assistant.

Extract the following fields and return ONLY valid JSON.

If any field is missing, return null.

Required fields:

invoice_number
invoice_date
due_date
billed_by
billed_to
line_items
subtotal
discount
tax_or_gst
total_amount
currency
payment_method
notes

Rules:
1. Return only JSON.
2. No markdown.
3. No explanations.
4. Missing values must be null.
5. Never guess values.
6. line_items should be a list.

Invoice Text:

{cleaned_text}
"""

        try:

            # Send to Gemini
            response = model.generate_content(
                prompt
            )

            response_text = (
                response.text
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            # Convert JSON string to dictionary
            invoice_data = json.loads(
                response_text
            )

            # Create output filename
            output_file = os.path.join(
                "outputs",
                f"output_{filename.replace('.pdf', '.json')}"
            )

            # Save JSON
            save_json(
                invoice_data,
                output_file
            )

            print(
                f"Saved: {output_file}"
            )

        except Exception as e:

            print(
                f"Error processing {filename}: {e}"
            )

print("\nAll invoices processed successfully!")