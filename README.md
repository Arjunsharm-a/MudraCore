# MudraCore - Real-Time Indian Classical Dance Mudra Recognition

MudraCore is a computer vision project developed for the Smart India Hackathon. It uses machine learning to identify Bharatanatyam mudras (hand gestures) from a live webcam feed in real-time, supporting two-hand recognition.

## ✨ Features

-   **Real-Time, Two-Hand Recognition:** Accurately identifies mudras from both hands simultaneously.
-   **Data-Efficient Blueprint System:** Learns from a small set of example images without needing to train a large, complex AI model.
-   **Scalable Gesture Library:** Easily teach the system new mudras by adding a folder of their images and re-running the data creation script.

## 🛠️ How It Works

This project uses an efficient, two-step process:

1.  **Blueprint Creation (`create_gesture_data.py`):**
    -   The script processes folders of mudra images (located in `mudra_images/`).
    -   It uses Google's MediaPipe to extract the 3D coordinates of 21 key hand landmarks for each image.
    -   This geometric "blueprint" for each mudra is saved into a `gesture_data.json` file.

2.  **Real-Time Recognition (`app.py`):**
    -   The application captures live video from the user's webcam.
    -   For each frame, it extracts the landmarks of the user's hands.
    -   It then calculates the mathematical distance between the live hand's shape and every blueprint in its library.
    -   The name of the blueprint with the smallest distance (the closest match) is displayed on the screen.

## 🚀 How to Run This Project

Follow these steps to run MudraCore on your local machine.

**1. Clone the Repository**
```bash
git clone [https://github.com/YOUR_USERNAME/MudraCore.git](https://github.com/Arjunsharm-a/MudraCore.git)
cd MudraCore