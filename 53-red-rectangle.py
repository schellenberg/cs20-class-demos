import image

width = 600
height = 400

screen = image.ImageWin(width, height)
img = image.EmptyImage(width, height)

red_pixel = image.Pixel(255, 0, 0)
for x in range(25, 275):
    for y in range(200, 375):
        img.set_pixel(x, y, red_pixel)

    img.draw(screen)