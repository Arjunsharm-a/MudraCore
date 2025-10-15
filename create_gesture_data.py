# This script will build our library of mudra "blueprints".

import cv2
import mediapipe as mp
import os  # This library lets us work with files and folders.
import json # This library lets us save our data in a nice format.

# --- Setup ---
# Get the MediaPipe Hands model ready.
mp_hands = mp.solutions.hands
# For processing static images, we set static_image_mode to True.
hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1)

# The path to our folder of mudra images.
IMAGE_DATA_PATH = "mudra_images"

# This is where we will store all the "blueprints" we create.
gesture_data = {}

# --- Main Logic ---
print("Starting blueprint creation process...")

# os.walk will go through all folders and files in a given path.
# For each folder, it gives us the folder path, the sub-folders, and the files.
for folder_name, _, file_list in os.walk(IMAGE_DATA_PATH):
    # The name of the mudra is the name of the folder.
    # We use os.path.basename to get just the folder name (e.g., "pataka").
    mudra_name = os.path.basename(folder_name)

    # We skip the root "mudra_images" folder itself.
    if mudra_name == IMAGE_DATA_PATH:
        continue
    
    print(f"Processing mudra: {mudra_name}")
    # We create a list to hold all the blueprints for this one mudra.
    gesture_data[mudra_name] = []

    # Loop through every image file in the current mudra's folder.
    for file_name in file_list:
        # Create the full path to the image file.
        image_path = os.path.join(folder_name, file_name)
        
        # Read the image using OpenCV.
        image = cv2.imread(image_path)
        if image is None:
            print(f"  Could not read image: {file_name}")
            continue

        # Convert the image to RGB for MediaPipe.
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        
        # Process the image to find the hand.
        results = hands.process(image_rgb)
        
        # If a hand was found...
        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            
            # Create a temporary list to hold the coordinates for this one blueprint.
            landmark_list = []
            for landmark in hand_landmarks.landmark:
                landmark_list.append([landmark.x, landmark.y, landmark.z])
            
            # Add the new blueprint to our data for the current mudra.
            gesture_data[mudra_name].append(landmark_list)
            print(f"  Successfully created blueprint from: {file_name}")
        else:
            print(f"  No hand found in: {file_name}")

# --- Saving the Data ---
# After processing all images, save the entire gesture_data dictionary to a file.
with open("gesture_data.json", "w") as f:
    json.dump(gesture_data, f)

print("\nBlueprint creation complete!")
print("All gesture data has been saved to gesture_data.json")