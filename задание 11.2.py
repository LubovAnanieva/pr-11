import os
from PIL import Image

files = os.listdir()

for file in files:
    if file.endswith('.jpeg') or file.endswith('.jpg') or file.endswith('.png'):
        image = Image.open(file)
        image.show()
        print(f"Размер: {image.size}")
        print(f"Формат: {image.format}")
        print(f"Цветовая модель: {image.mode}")