from PIL import Image, ImageFilter, ImageDraw, ImageFont
#PIL or python imaging library allows to open, manipulate and save images in image format

image = Image.open("garden.jpeg") #takes image from file and opens it
image.show() #shows image when executed

image_filter = image.filter(ImageFilter.EDGE_ENHANCE())
image_filter.show()
#image filter library allows image to be modified