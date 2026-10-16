# lista 2 zad 2

from PIL import Image

def generate_image_with_custom_size(input_path: str, output_path: str, size: tuple[int]):
    """Funkcja zapisująca dany obraz jako nowy z zadanym rozmiarem(size)"""
    image = Image.open(input_path)
    image.thumbnail(size)
    image.save(output_path)

generate_image_with_custom_size("Lista 2/example inputs/obraz.jpg","Lista 2/example outputs/obraz_202.jpg",(300,300))