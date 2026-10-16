# lista 2 zad 5

from PIL import Image

def save_with_watermark(
       input_path: str,watermark_path: str,
       output_path: str,size: tuple[int],
       watermark_location: tuple[int],alpha: int
       ):
       """Zapisuje obraz z zadanym znakiem wodnym"""
       image = Image.open(input_path)
       image.putalpha(255)
       watermark = Image.open(watermark_path)
       watermark.thumbnail(size)
       watermark.putalpha(alpha)
       image.paste(watermark, watermark_location, mask= watermark)
       image.save(output_path)

save_with_watermark("Lista 2/example inputs/obraz.jpg", "Lista 2/example inputs/watermark.jpg", "Lista 2/example outputs/obraz+watermark.png",
                    size=(400,400), watermark_location=(1380,1200),alpha=100)