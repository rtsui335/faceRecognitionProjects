from PIL import Image
import face_recognition

#loads the jpeg file into an array
family_photo = face_recognition.load_image_file("./photo/familypicture.jpg")
#picture = Image.fromarray(family_photo)
#picture.show()
#finds all the faces in the image
face_locations = face_recognition.face_locations(family_photo, model="cnn")
print(f"Image shape: {family_photo.shape}")

#prints number of faces in photo
print("There are {} face(s) in this photo".format(len(face_locations)))
face_count = 0

for face_location in face_locations:
    face_count += 1
    top,right,bottom,left = face_location
    print(f"Face {face_count}... Top: {top}, Right: {right}, Bottom: {bottom}, Left: {left}")
    face_image = family_photo[top:bottom, left:right]
    pil_image= Image.fromarray(face_image)
    pil_image.show()