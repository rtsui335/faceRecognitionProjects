import face_recognition

photo_cartman = face_recognition.load_image_file("./cartman/cartman.jpg", "RGB")
encodings_cartman = face_recognition.face_encodings(photo_cartman)

print(encodings_cartman)