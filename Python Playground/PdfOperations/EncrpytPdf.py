from pypdf import PdfReader, PdfWriter

# Open the original PDF file
reader = PdfReader('/home/bandaru/Desktop/PdfOperations/Dubai.pdf')

# Create a PdfWriter object
writer = PdfWriter()

# Get the number of pages
num_pages = len(reader.pages)

# Iterate through every page and add it to the new writer object
for i in range(num_pages):
    page = reader.pages[i]
    writer.add_page(page)

# Set a password for the output PDF
password = "786786"

# Encrypt the new PDF
writer.encrypt(password)

# Write the encrypted PDF to a new file
with open('/home/bandaru/Desktop/PdfOperations/Dubai_encrypted.pdf', "wb") as f:
    writer.write(f)

print("PDF encrypted successfully.")
