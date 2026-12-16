import image

rooster = image.Image("rooster.jpg")
width = rooster.get_width()
height = rooster.get_height()

window = image.ImageWin(width, height)
rooster.draw(window)

for y in range(height):
    for x in range(width):
        pixel = rooster.get_pixel(x, y)
        
        r = pixel.get_red()
        g = pixel.get_green()
        b = pixel.get_blue()
        
        average = (r + g + b) / 3
        new_pixel = image.Pixel(average, average, average)
        
        if x > width/2:
            rooster.set_pixel(x, y, new_pixel)
    rooster.draw(window)