from pypdf import PdfReader, PdfWriter

# Create a PdfWriter object
out = PdfWriter()

# Open encrypted PDF file with PdfReader
reader = PdfReader("/home/bandaru/Desktop/PdfOperations/Dubai_encrypted.pdf")

# Store correct password in a variable
password = "786786"

# Check if the file is encrypted
if reader.is_encrypted:
    # If encrypted, decrypt it with the password
    reader.decrypt(password)

    # Now, the file is unlocked, so we can iterate through pages
    for idx in range(len(reader.pages)):
        # Get the page at index idx
        page = reader.pages[idx]

        # Add the page to the output file
        out.add_page(page)

    # Write the decrypted file to a new location
    with open("/home/bandaru/Desktop/PdfOperations/Dubai_decrypted.pdf", "wb") as f:
        out.write(f)

    print("File decrypted successfully.")
else:
    # If the file is not encrypted, print a message
    print("File already decrypted.")
