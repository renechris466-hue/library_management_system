from PIL import Image
from PIL import ImageDraw

img = Image.new(
    "RGB",
    (800, 400),
    color="white"
)

draw = ImageDraw.Draw(img)

text = """
Book Name: Clean Code
Borrower: Rene
Borrow Date: 08/07/2026
Return Date:
"""

draw.text(
    (50, 50),
    text,
    fill="black"
)

img.save("test.png")

print("Image Created")