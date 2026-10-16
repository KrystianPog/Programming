# lista 3 zad 4

import cv2
import qrcode

def qrcode_maker(message: str, output_path: str):
    "Tworzy kod QR kodujący zadaną wiadomość"
    img = qrcode.make(message)
    img.save(output_path)

def qrcode_reader(input_path: str):
    "Odczytuje wiadomość z kodu QR"
    img = cv2.imread(input_path)
    detector = cv2.QRCodeDetector()
    data, bbox, straight_qrcode = detector.detectAndDecode(img)
    print(data)

qrcode_maker("Test kodu QR", "Lista 3/example outputs/kod_QR.png")
qrcode_reader("Lista 3/example outputs/kod_QR.png")