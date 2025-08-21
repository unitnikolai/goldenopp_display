import ST7789
from PIL import Image, ImageDraw, ImageFont
from time import sleep

# Initialize the display
disp = ST7789.ST7789(
    port=0,
    cs=0,
    rst=25,
    dc=24,
    backlight=18,
    spi_speed_hz=16000000
)

disp._spi.mode = 3
disp.reset()
disp._init()

# Set display dimensions
width, height = 240, 240

# Load and resize the image
image = Image.open("goldenopportunity.png")  # Replace with your actual image filename
image = image.resize((width, height), resample=Image.LANCZOS)

# Prepare font
font = ImageFont.load_default()

# Messages to display
message1 = "YOU HAVE FOUND THE GOLDEN OPPORTUNITY!"
message2 = "THE CODE IS 42069. "
message3 = "REDEEM ON GOLDENOPPORTUNITYGAMES.COM. "
message4 = "THANK YOU FOR PLAYING."
message5 = "balls"

# Golden color (RGB)
gold = (255, 215, 0)

# Start loop
while True:
    disp.display(image)
    sleep(2)

    img1 = Image.new("RGB", (width, height), (0, 0, 0))
    draw1 = ImageDraw.Draw(img1)
    draw1.text((10, 100), message1, font=font, fill=gold)
    disp.display(img1)
    sleep(2)

    img2 = Image.new("RGB", (width, height), (0, 0, 0))
    draw2 = ImageDraw.Draw(img2)
    draw2.text((10, 100), message2, font=font, fill=gold)
    disp.display(img2)
    sleep(3)

    img3 = Image.new("RGB", (width, height), (0, 0, 0))
    draw3 = ImageDraw.Draw(img3)
    draw3.text((10, 100), message3, font=font, fill=gold)
    disp.display(img3)
    sleep(3)

    img4 = Image.new("RGB", (width, height), (0, 0, 0))
    draw4 = ImageDraw.Draw(img4)
    draw4.text((10, 100), message4, font=font, fill=gold)
    disp.display(img4)
    sleep(3)

    img5 = Image.new("RGB", (width, height), (0, 0, 0))
    draw5 = ImageDraw.Draw(img5)
    draw5.text((10, 100), message5, font=font, fill=gold)
    disp.display(img5)
    sleep(3)