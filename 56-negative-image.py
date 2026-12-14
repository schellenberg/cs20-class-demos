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
        
        new_pixel = image.Pixel(255 - red, 255 - green, 255 - blue)
        
        sneakers.set_pixel(x, y, new_pixel)
        
    sneakers.draw(canvas)