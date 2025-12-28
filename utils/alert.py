import threading
import time
from playsound import playsound

# Global variable to track if alarm is currently playing to prevent overlapping alarms
alarm_playing = False

def play_alarm(sound_file="alarm.wav"):
    """
    Play the alarm sound in a non-blocking way to prevent overlapping alarms.
    
    Args:
        sound_file (str): Path to the alarm sound file
    """
    global alarm_playing
    
    # Check if alarm is already playing to avoid overlapping sounds
    if not alarm_playing:
        alarm_playing = True
        
        # Create a thread to play the sound so it doesn't block the main thread
        def play_sound():
            global alarm_playing
            try:
                playsound(sound_file)
            except Exception as e:
                print(f"Error playing alarm sound: {e}")
            finally:
                # Reset the alarm playing flag after the sound finishes
                time.sleep(0.1)  # Small delay to ensure the sound completes
                alarm_playing = False
        
        # Start the sound playing in a separate thread
        sound_thread = threading.Thread(target=play_sound)
        sound_thread.daemon = True  # Thread will close when main program closes
        sound_thread.start()