from PyPDF2 import PdfReader, PdfWriter
pdf_file_path = 'file1test.pdf'
pdf = PdfReader(pdf_file_path)


pdf_writer = PdfWriter()

for page_num in range(2,6):
    pdf_writer.add_page(pdf.pages[page_num])

with open('testnewoutput.pdf', 'wb') as out:
    pdf_writer.write(out)

print('PDF file has been split')

#merger for two pdf files
merger = PdfMerger()
merger.append("file1.pdf") #file1
merger.append("file2.pdf") #file2
with open("merged15.pdf", "wb") as f:
    merger.write(f)
merger.close()