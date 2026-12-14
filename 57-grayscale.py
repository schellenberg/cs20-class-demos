import image

sneakers = image.Image("sneakers.jpg")
width = sneakers.get_width()
height = sneakers.get_height()

canvas = image.ImageWin(width, height)
sneakers.draw(canvas)


for x in range(width):
    for y in range(height):
        the_pixel = sneakers.get_pixel(x, y)
        
        red = the_pixel.get_red()
        green = the_pixel.get_green()
        blue = the_pixel.get_blue()

        average = (red + green + blue) / 3
        new_pixel = image.Pixel(average, average, average)
        
        sneakers.set_pixel(x, y, new_pixel)
        
    sneakers.draw(canvas)