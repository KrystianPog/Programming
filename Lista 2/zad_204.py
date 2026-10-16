# lista 2 zad 4

from PyPDF2 import PdfFileReader, PdfFileWriter

def split_pdf(input_path: str, output_path: str, splits: list[int]):
    """Funkcja dzieląca plik PDF na mniejsze o wybranych stronach bedącymi przedziałami pomiedzy zadanymi liczbami"""
    splits.sort()
    file = PdfFileReader(input_path)
    number_of_pages = file.getNumPages()
    
    if number_of_pages < splits[-1]:
        return "Nie ma tylu stron"

    else:
        for i in range(len(splits)):
            output = PdfFileWriter()
            if (i==0):
                for index in range(splits[i]):
                    output.addPage(file.getPage(index))
                
                with open(f'{output_path}-[1,{splits[i]}].pdf', "wb") as output_stream:
                    output.write(output_stream)

            else:
                for index in range(splits[i-1], splits[i]):
                    output.addPage(file.getPage(index))
        
                with open(f'{output_path}-({splits[i-1]},{splits[i]}].pdf', "wb") as output_stream:
                    output.write(output_stream)


split_pdf("Lista 2/example inputs/plik.pdf", "Lista 2/example outputs/nowy_plik", [3,5,11])