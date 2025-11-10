from pypdf import PdfReader, PdfWriter

def add_watermark(wmFile, pageObj):
    # creating pdf reader object of watermark pdf file
    reader = PdfReader(wmFile)

    # merging watermark pdf's first page with the passed page object
    pageObj.merge_page(reader.pages[0])

    # returning watermarked page object
    return pageObj

def main():
    # watermark pdf file name (this should be a separate watermark PDF)
    mywatermark = fr'/home/bandaru/Desktop/PdfOperations/Dubai.pdf' # Update with correct watermark file

    # original pdf file name
    origFileName = fr'/home/bandaru/Desktop/PdfOperations/Dubai.pdf'

    # new pdf file name
    newFileName = fr'/home/bandaru/Desktop/PdfOperations/DubaiWatermarked.pdf'

    # creating pdf File object of original pdf
    with open(origFileName, 'rb') as pdfFileObj:
        # creating a pdf Reader object
        reader = PdfReader(pdfFileObj)

        # creating a pdf writer object for the new pdf
        writer = PdfWriter()

        # adding watermark to each page
        for page in range(len(reader.pages)):
            # creating watermarked page object
            print(1)
            wmpageObj = add_watermark(mywatermark, reader.pages[page])

            # adding watermarked page object to pdf writer
            writer.add_page(wmpageObj)

        # writing watermarked pages to the new file
        with open(newFileName, 'wb') as newFile:
            writer.write(newFile)

    print("Watermark applied successfully to the PDF.")

if __name__ == "__main__":
    # calling the main function
    main()
