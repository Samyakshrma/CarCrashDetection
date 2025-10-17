import cv2
import os

# --- SETTINGS ---
VIDEO_SOURCE = "carcrash.mov"  # <--- IMPORTANT: SET YOUR VIDEO PATH HERE
FRAMES_DIR = "accident_detection/frames"    # The folder where frames will be saved
# ----------------

# Create the frames directory if it doesn't exist
if not os.path.exists(FRAMES_DIR):
    print(f"Creating directory: {FRAMES_DIR}")
    os.makedirs(FRAMES_DIR)

# Open the video file
cap = cv2.VideoCapture(VIDEO_SOURCE)
if not cap.isOpened():
    print(f"Error: Could not open video file {VIDEO_SOURCE}")
    exit()

frame_count = 0
print("Starting frame extraction...")

while True:
    # Read one frame from the video
    ret, frame = cap.read()

    # If 'ret' is False, the video has ended
    if not ret:
        break

    # Construct the output file name
    frame_filename = os.path.join(FRAMES_DIR, f"frame{frame_count}.jpg")

    # Save the frame as a JPG image
    cv2.imwrite(frame_filename, frame)

    frame_count += 1

    # Print progress every 100 frames
    if frame_count % 100 == 0:
        print(f"Extracted {frame_count} frames...")

print(f"\nDone! Extracted a total of {frame_count} frames to '{FRAMES_DIR}'.")
cap.release()