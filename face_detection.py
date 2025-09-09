#HOG (istorgram Oriented Gradient) and Convolution Neural Network (CNN) are both an algorightm for detecting faces
#CNN takes more time to run
from PIL import Image
import face_recognition

photo_cartman = face_recognition.load_image_file( "./cartman/cartman.jpg")
print(photo_cartman.shape)
photo_of_cartman = Image.fromarray(photo_cartman)
photo_of_cartman.show()

l = face_recognition.face_locations(photo_cartman, model = "hog") #model can be cnn but it will take longer
if len(l) == 0:
    print("No faces detected.")
    exit()
print(l)

top = l[0][0]
right = l[0][1]
bottom = l[0][2]
left = l[0][3]

cartman_face = photo_cartman[top:bottom, left:right]
print(photo_cartman.shape)

cartman_face_image = Image.fromarray(cartman_face)
cartman_face_image.show()