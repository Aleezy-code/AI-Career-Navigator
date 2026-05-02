import PyPDF2
import io

def extract_text(file_storage):
    """
    PDF file se text nikalta hai aur use clean karta hai.
    file_storage: Flask file object ya bytes.
    """
    text = ""
    try:
        # File ko read karna (BytesIO handle karta hai memory streams ko)
        pdf_file = io.BytesIO(file_storage.read())
        reader = PyPDF2.PdfReader(pdf_file)
        
        # Har page se text nikalna
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

        # Clean the text (Extra spaces aur newlines hatana)
        clean_text = " ".join(text.split())
        
        return clean_text

    except Exception as e:
        print(f"Error parsing PDF: {e}")
        return ""

def validate_pdf(file):
    """
    Check karta hai ke file waqai PDF hai ya nahi.
    """
    return file.filename.endswith('.pdf')