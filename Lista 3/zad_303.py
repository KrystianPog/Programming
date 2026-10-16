# lista 3 zad 3

from PyPDF2 import PdfFileMerger, PdfFileReader

def merge_pdfs(list_of_directories: list[str], output_path: str):
    """Funkcja łącząca listę pdfów i zapisuje jako output_path"""
    output = PdfFileMerger()
    for pdf in list_of_directories:
        file = PdfFileReader(pdf)
        output.append(file)

    output.write(output_path)

merge_pdfs(["Lista 3/example inputs/nowy_plik-[1,3].pdf","Lista 3/example inputs/nowy_plik-(3,5].pdf","Lista 3/example inputs/nowy_plik-(5,11].pdf"],"Lista 3/example outputs/scalony_plik.pdf")