import cv2
import numpy as np
import os

def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, clf, user_mapping):
    """
    Draws a boundary around detected faces and identifies them.
    """
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    features = classifier.detectMultiScale(gray_img, scaleFactor, minNeighbors)

    for (x, y, w, h) in features:
        cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)

        # Predict the ID and calculate confidence
        id, pred = clf.predict(gray_img[y:y + h, x:x + w])
        confidence = int(100 * (1 - pred / 300))

        if confidence > 70:
            name = user_mapping.get(id, "UNKNOWN")
            cv2.putText(img, f"{name} ({confidence}%)", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2, cv2.LINE_AA)
        else:
            cv2.putText(img, "UNKNOWN", (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2, cv2.LINE_AA)

    return img

# Check if the classifier file exists
if not os.path.exists("classifier.xml"):
    print("Error: 'classifier.xml' file not found. Make sure you have trained your model.")
    exit()

# Load face detection classifier and trained recognizer
faceCascade = cv2.CascadeClassifier("C:\\Users\\Tanishka\\Desktop\\smart mirror\\haarcascade_frontalface_default.xml")
clf = cv2.face.LBPHFaceRecognizer_create()
clf.read("classifier.xml")

# Mapping IDs to user names
user_mapping = {
    1: "Harshit",
    2: "Tanishka"
}

# Initialize video capture
video_capture = cv2.VideoCapture(0)  # 0 for default webcam, 1 for external camera
if not video_capture.isOpened():
    print("Error: Unable to access the camera. Please check your device.")
    exit()

print("Press 'Enter' to exit.")

while True:
    ret, img = video_capture.read()
    if not ret:
        print("Error: Failed to capture frame. Check your camera connection.")
        break

    # Perform face detection and recognition
    img = draw_boundary(img, faceCascade, 1.3, 6, (255, 255, 255), clf, user_mapping)


    # Display the video feed
    cv2.imshow("Face Detection and Recognition", img)

    # Break the loop on 'Enter' key press
    if cv2.waitKey(1) == 13:  # 13 is the ASCII code for 'Enter'
        break

# Release resources
video_capture.release()
cv2.destroyAllWindows()