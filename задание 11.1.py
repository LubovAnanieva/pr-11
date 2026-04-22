import os
from PIL import Image, ImageFilter
path = os.mkdir("sharpen")
u = "sharpen"
images = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]
for file in images:
    p = Image.open(file)
    sharpen_image = p.filter(ImageFilter.SHARPEN)
    sharpen_image.save(u + '/f' + file)