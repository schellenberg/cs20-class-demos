import image

width = 600
height = 800

easel = image.ImageWin(width, height)
some_image = image.EmptyImage(width, height)

blue_pixel = image.Pixel(0, 0, 255)
for y in range(height):
    for x in range(width):
        some_image.set_pixel(x, y, blue_pixel)

    some_image.draw(easel)