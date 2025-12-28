import numpy as np
import cv2

def calculate_ear(eye_landmarks):
    """
    Calculate the Eye Aspect Ratio (EAR) for the given eye landmarks.
    
    The EAR is computed as the ratio of the vertical eye landmarks 
    distance to the horizontal eye landmarks distance.
    
    Formula: EAR = (||p2 - p6|| + ||p3 - p5||) / (2 * ||p1 - p4||)
    where:
    - p1, p4 are horizontal eye corners
    - p2, p3, p5, p6 are vertical eye landmarks
    
    Args:
        eye_landmarks: List of 6 landmarks for an eye (x, y coordinates)
        
    Returns:
        float: The Eye Aspect Ratio value
    """
    # Calculate the Euclidean distances between the vertical eye landmarks
    # Vertical distances: between upper and lower eyelid points
    A = np.linalg.norm(eye_landmarks[1] - eye_landmarks[5])  # Distance between point 2 and 6
    B = np.linalg.norm(eye_landmarks[2] - eye_landmarks[4])  # Distance between point 3 and 5
    
    # Calculate the Euclidean distance between the horizontal eye landmarks
    # Horizontal distance: between left and right eye corners
    C = np.linalg.norm(eye_landmarks[0] - eye_landmarks[3])  # Distance between point 1 and 4
    
    # Calculate EAR using the formula
    # EAR = (A + B) / (2 * C)
    ear = (A + B) / (2.0 * C)
    
    return ear