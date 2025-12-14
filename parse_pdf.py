import os
import sys
from pypdf import PdfReader

def parse_pdf_to_markdown(pdf_path, output_path):
    """
    Parses a PDF file and saves the extracted text to a markdown file.
    """
    if not os.path.exists(pdf_path):
        print(f"Error: File not found at {pdf_path}")
        return

    try:
        reader = PdfReader(pdf_path)
        number_of_pages = len(reader.pages)
        print(f"Parsing PDF: {pdf_path}")
        print(f"Total Pages: {number_of_pages}")

        markdown_content = f"# PDF Content: {os.path.basename(pdf_path)}\n\n"

        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                markdown_content += f"## Page {i + 1}\n\n"
                markdown_content += text + "\n\n"
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)
        
        print(f"Successfully converted PDF to Markdown at: {output_path}")

    except Exception as e:
        print(f"An error occurred during parsing: {e}")

if __name__ == "__main__":
    # Hardcoded paths based on current context
    # ideally these could be arguments, but for this specific task this ensures simplicity
    input_pdf = os.path.join("docs", "creativity-by-mihaly-csikszentmihalyi.pdf")
    output_md = os.path.join("docs", "creativity-by-mihaly-csikszentmihalyi.md")
    
    parse_pdf_to_markdown(input_pdf, output_md)
