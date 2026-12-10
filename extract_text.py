import sys
import os
from pathlib import Path
import PyPDF2

def extract_pdf_text(pdf_path: str, output_path: str):
    try:
        reader = PyPDF2.PdfReader(pdf_path)
        with open(output_path, 'w', encoding='utf-8') as out_file:
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                out_file.write(f"--- Page {i+1} ---\n")
                out_file.write(text or "[No text extracted]\n")
                out_file.write("\n\n")
        print(f"Extracted text to {output_path}")
    except Exception as e:
        print(f"Error extracting PDF: {e}")

if __name__ == "__main__":
    # Default PDF path
    default_pdf = os.path.join(os.getcwd(), "Documents", "SmartThings_Food_2.0_전략_기획서__풀_키친_디바이스_중심_개편안.pdf")
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else default_pdf
    output_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.getcwd(), "report.txt")
    extract_pdf_text(pdf_path, output_path)
