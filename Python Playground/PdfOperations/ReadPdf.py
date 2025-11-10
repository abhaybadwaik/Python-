from pypdf import PdfReader

path = '/home/bandaru/Desktop/PdfOperations/Dubai.pdf'  # Use lowercase 'path'

reader = PdfReader(path)

print(len(reader.pages))  # This prints the number of pages in the PDF
page = reader.pages[0]   # Access the first page

Pdf_Data = page.extract_text()  # Extract text from the first page
print(Pdf_Data)
