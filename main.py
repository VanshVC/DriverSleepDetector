"""
Driver Sleep/Drowsiness Detection System

This program detects driver drowsiness in real time using a webcam by monitoring 
eye closure and triggers an alarm if eyes remain closed for a continuous duration.

The system uses MediaPipe Face Landmarker to detect facial landmarks and calculates 
the Eye Aspect Ratio (EAR) to determine if the eyes are closed.
"""

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from utils.ear import calculate_ear
from utils.alert import play_alarm

# Configuration parameters
EAR_THRESHOLD = 0.25  # Threshold below which we consider eyes as closed
CLOSED_EYE_FRAME_LIMIT = 20  # Number of consecutive frames with closed eyes to trigger alarm

def main():
    """
    Main function to run the drowsiness detection system.
    Initializes webcam, MediaPipe Face Landmarker, and processes frames in real-time.
    """
    # Create a FaceLandmarker object with default settings
    # Using the bundled model from MediaPipe
    base_options = python.BaseOptions(model_asset_path='face_landmarker.task')
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        output_face_blendshapes=True,
        output_facial_transformation_matrixes=True,
        num_faces=1
    )
    
    # Initialize the face landmarker
    # Note: This requires the face_landmarker.task model file to be downloaded
    # You can download it from: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
    try:
        detector = vision.FaceLandmarker.create_from_options(options)
    except:
        print("Error: Face Landmarker model file not found.")
        print("Please download 'face_landmarker.task' from MediaPipe models and place it in the project directory.")
        print("Alternatively, install an older version of mediapipe that supports the solutions API.")
        return

    # Initialize webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return
    
    # Counter for consecutive frames with closed eyes
    closed_eye_frame_counter = 0
    
    print("Drowsiness Detection System Started")
    print("Press 'q' to quit")
    
    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Could not read frame from webcam.")
            break
        
        # Get frame dimensions
        h, w, _ = frame.shape
        
        # Convert frame to RGB (MediaPipe requires RGB input)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Convert to MediaPipe Image format
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        
        # Process the frame to detect face landmarks
        detection_result = detector.detect(mp_image)
        
        # If face landmarks are detected
        if detection_result.face_landmarks:
            # Get the first face landmarks
            face_landmarks = detection_result.face_landmarks[0]
            
            # Convert landmarks to list of (x, y) coordinates
            landmarks = []
            for landmark in face_landmarks:
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                landmarks.append((x, y))
            
            # Define indices for left and right eye landmarks
            # Based on MediaPipe face landmarker landmark documentation
            left_eye_indices = [362, 385, 387, 263, 373, 380]  # Left eye landmarks
            right_eye_indices = [33, 160, 158, 133, 153, 144]  # Right eye landmarks
            
            # Extract left and right eye landmarks
            left_eye_landmarks = np.array([landmarks[i] for i in left_eye_indices])
            right_eye_landmarks = np.array([landmarks[i] for i in right_eye_indices])
            
            # Calculate EAR for both eyes
            left_ear = calculate_ear(left_eye_landmarks)
            right_ear = calculate_ear(right_eye_landmarks)
            
            # Average EAR for both eyes
            avg_ear = (left_ear + right_ear) / 2.0
            
            # Draw face landmarks on the frame
            for idx, landmark in enumerate(face_landmarks):
                x = int(landmark.x * w)
                y = int(landmark.y * h)
                # Draw a small circle for each landmark
                cv2.circle(frame, (x, y), 1, (0, 255, 0), -1)
            
            # Draw connections for the eyes specifically
            # Left eye
            for i in range(len(left_eye_indices) - 1):
                start_point = landmarks[left_eye_indices[i]]
                end_point = landmarks[left_eye_indices[i + 1]]
                cv2.line(frame, start_point, end_point, (0, 255, 0), 1)
            # Connect last to first to close the shape
            cv2.line(frame, landmarks[left_eye_indices[-1]], landmarks[left_eye_indices[0]], (0, 255, 0), 1)
            
            # Right eye
            for i in range(len(right_eye_indices) - 1):
                start_point = landmarks[right_eye_indices[i]]
                end_point = landmarks[right_eye_indices[i + 1]]
                cv2.line(frame, start_point, end_point, (0, 255, 0), 1)
            # Connect last to first to close the shape
            cv2.line(frame, landmarks[right_eye_indices[-1]], landmarks[right_eye_indices[0]], (0, 255, 0), 1)
            
            # Check if EAR is below threshold (indicating closed eyes)
            if avg_ear < EAR_THRESHOLD:
                closed_eye_frame_counter += 1
                
                # If eyes have been closed for more than the threshold frames
                if closed_eye_frame_counter >= CLOSED_EYE_FRAME_LIMIT:
                    # Trigger alarm
                    play_alarm("alarm.wav")
                    
                    # Display drowsy warning on frame
                    cv2.putText(
                        frame, 
                        "DROWSY!", 
                        (10, 100), 
                        cv2.FONT_HERSHEY_SIMPLEX, 
                        2, 
                        (0, 0, 255), 
                        4
                    )
            else:
                # Reset counter when eyes are open
                closed_eye_frame_counter = 0
            
            # Display EAR value on frame
            cv2.putText(
                frame, 
                f"EAR: {avg_ear:.2f}", 
                (10, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (255, 255, 255), 
                2
            )
            
            # Display threshold value on frame
            cv2.putText(
                frame, 
                f"Threshold: {EAR_THRESHOLD}", 
                (10, 80), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                0.7, 
                (255, 255, 255), 
                2
            )
        
        # Display the frame - with error handling for environments without GUI support
        try:
            cv2.imshow("Driver Sleep Detection", frame)
        except cv2.error:
            print("GUI not available in this environment. Processing continues without display.")
            break
        
        # Break loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Release resources
    cap.release()
    
    # Close windows - with error handling for environments without GUI support
    try:
        cv2.destroyAllWindows()
    except cv2.error:
        print("GUI not available, skipping window cleanup.")

if __name__ == "__main__":
    main()