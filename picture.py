import face_recognition
from itertools import combinations

photo_ryan = face_recognition.load_image_file("ryan01.jpeg")
photo_mingwei = face_recognition.load_image_file("mingwei.jpeg")
photo_jonathan = face_recognition.load_image_file("jonathan.jpg")
photo_matthew = face_recognition.load_image_file("matthew.jpeg")
photo_nick = face_recognition.load_image_file("nick.jpeg")

encodings_ryan = face_recognition.face_encodings(photo_ryan)[0]
encodings_mingwei = face_recognition.face_encodings(photo_mingwei)[0]
encodings_jonathan = face_recognition.face_encodings(photo_jonathan)[0]
encodings_matthew = face_recognition.face_encodings(photo_matthew)[0]
encodings_nick = face_recognition.face_encodings(photo_nick)[0]

names = ["Ryan", "Mingwei", "Jonathan", "Matthew", "Nick"]
encodings = [encodings_ryan, encodings_mingwei, encodings_jonathan, encodings_matthew, encodings_nick]

#this generates all possible pairs
pairs = list(combinations(range(len(encodings)), 2))  #indices for pairs

#takes the distance from each pair
distances = []
for i, j in pairs:
    dist = face_recognition.face_distance([encodings[i]], encodings[j])[0]
    distances.append((dist, i, j))

#this sorts the distances (lower distance means closer resemblance)
distances.sort(key=lambda x: x[0])

#prints the results
print("\nTop pairs with closest resemblance:")
for dist, i, j in distances:
    print(f"Pair: {names[i]} and {names[j]} | Distance: {dist:.4f}")