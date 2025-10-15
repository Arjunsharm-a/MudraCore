# This file contains the "Brain" of our project.

import json
import numpy as np # We'll use numpy for fast math

class GestureRecognizer:
    def __init__(self, gesture_data_path="gesture_data.json"):
        """
        When we create a GestureRecognizer, it will automatically load our
        blueprint data from the file.
        """
        print("Initializing Gesture Recognizer...")
        with open(gesture_data_path, "r") as f:
            self.gesture_data = json.load(f)
        print("Gesture data loaded successfully!")

    def recognize(self, hand_landmarks):
        """
        This is the main function. It takes the live hand landmarks from the webcam
        and returns the name of the recognized mudra.
        """
        if hand_landmarks is None:
            return "No Hand"

        # First, convert the live hand landmarks into a simple list of coordinates.
        live_landmarks_list = []
        for landmark in hand_landmarks.landmark:
            live_landmarks_list.append([landmark.x, landmark.y, landmark.z])
        
        # We use numpy arrays for faster calculations.
        live_landmarks_np = np.array(live_landmarks_list)

        # We need variables to keep track of the best match we've found so far.
        best_match_label = "Unknown"
        min_total_distance = float('inf') # Start with infinity

        # --- The Comparison Loop ---
        # Loop through each mudra in our blueprint library (e.g., "pataka", "musti").
        for mudra_name, blueprint_sets in self.gesture_data.items():
            # Loop through each individual blueprint we have for that mudra.
            for blueprint_landmarks_list in blueprint_sets:
                blueprint_landmarks_np = np.array(blueprint_landmarks_list)
                
                # Calculate the distance.
                # np.linalg.norm calculates the Euclidean distance between the two sets of points.
                # It's a single number representing how "different" the two hand shapes are.
                distance = np.linalg.norm(live_landmarks_np - blueprint_landmarks_np)

                # If this blueprint is a closer match than any we've seen before...
                if distance < min_total_distance:
                    # ...update our best match.
                    min_total_distance = distance
                    best_match_label = mudra_name
        
        # After checking all blueprints, return the name of the best one we found.
        return best_match_label