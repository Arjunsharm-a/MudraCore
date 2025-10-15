# This is our main application file, now upgraded for two hands.

import cv2
import mediapipe as mp
from gesture_recognizer import GestureRecognizer

# --- Setup ---
# Initialize our "Brain"
recognizer = GestureRecognizer()

# Setup MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False, 
    max_num_hands=2, 
    min_detection_confidence=0.7
)
mp_drawing = mp.solutions.drawing_utils

# Turn on the webcam
cap = cv2.VideoCapture(0)

# --- Main Loop ---
while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Ignoring empty camera frame.")
        continue

    # Flip the image horizontally for a natural selfie-view
    # <-- THE FIX IS HERE! We changed cv to cv2
    image = cv2.flip(image, 1)
    
    # Convert the BGR image to RGB for MediaPipe.
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Process the image to find all hands
    results = hands.process(image_rgb)

    # Convert the image color back to BGR for OpenCV to display
    image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            recognized_gesture = recognizer.recognize(hand_landmarks)

            mp_drawing.draw_landmarks(
                image,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS)
            
            x = int(hand_landmarks.landmark[0].x * image.shape[1])
            y = int(hand_landmarks.landmark[0].y * image.shape[0])

            cv2.putText(image, recognized_gesture, 
                        (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1,
                        (0, 255, 0), 2, cv2.LINE_AA)

    cv2.imshow('MudraCore', image)

    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()