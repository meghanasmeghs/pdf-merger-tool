# pdf_merger.py
import PyPDF2
import os

def merge_pdfs(pdf_list, output):
    merger = PyPDF2.PdfMerger()
    for pdf in pdf_list:
        if pdf.endswith(".pdf"):
            merger.append(pdf)
    merger.write(output)
    merger.close()

# Example usage
pdf_files = ["file1.pdf", "file2.pdf"]
merge_pdfs(pdf_files, "merged_output.pdf")