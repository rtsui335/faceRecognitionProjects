import face_recognition
from PIL import Image
photo_cartman = face_recognition.load_image_file(
    "./cartman/cartman01.jpeg", "RGB")
    #filename, and takes dimesions of the picture in RGB
photo_stan = face_recognition.load_image_file("./cartman/stan01.jpeg", "RGB")
photo_kyle = face_recognition.load_image_file("./cartman/kyle01.jpeg", "RGB")

print("The shapes of each image...")
print("Cartman Photo...", photo_cartman.shape)
#prints (215, 234,3)
print("Stan Photo...", photo_stan.shape)

print("Kyle Photo...", photo_kyle.shape)

PIL_image_cartman = Image.fromarray(photo_cartman)
PIL_image_cartman.show()

PIL_image_stan = Image.fromarray(photo_stan)
PIL_image_stan.show()

PIL_image_kyle = Image.fromarray(photo_kyle)
PIL_image_kyle.show()