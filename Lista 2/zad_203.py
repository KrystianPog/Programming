# lista 2 zad 3

from datetime import date
from zipfile import ZIP_DEFLATED, ZipFile
import os

def make_archive(list_of_directories: list[str]):
    """Funkcja tworząca archiwum zip z zadanych folderów"""
    zip_file = ZipFile(f'Lista 2/example outputs/{date.today()}.archiwum.zip', 'w')
    for direction in list_of_directories:
        for (root,dirs,files) in os.walk(direction):
            for file in files:
                path = os.path.join(root, file)
                zip_file.write(path, compress_type=ZIP_DEFLATED)

    zip_file.close()

make_archive(["Lista 2/example inputs/folder1","Lista 2/example inputs/folder2","Lista 2/example inputs/folder3"])