import image

moon = image.Image("moon.jpg")
width = moon.get_width()
height = moon.get_height()

window = image.ImageWin(width, height)
moon.draw(window)

for y in range(height):
    for x in range(width):
        pixel = moon.get_pixel(x, y)
        
        r = pixel.get_red()
        g = pixel.get_green()
        b = pixel.get_blue()
        
        if r + g + b < 30:
            new_pixel = image.Pixel(255, 0, 0)
            moon.set_pixel(x, y, new_pixel)
        else:
            new_pixel = image.Pixel(r, g, b + 100)
            moon.set_pixel(x, y, new_pixel)
        
    moon.draw(window)
