import cv2
import mediapipe as mp
import pyautogui
import time

# Initialize MediaPipe Hands module
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Start webcam
cap = cv2.VideoCapture(0)

# Gesture cooldown timer to avoid repeated triggers
cooldown_duration = 1  # seconds
last_swipe_time = 0

# Main loop
while True:
    success, frame = cap.read()
    if not success:
        break

    # Convert to RGB for MediaPipe processing
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    # Get frame dimensions
    height, width, _ = frame.shape

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Get x-coordinates of wrist and index fingertip
            wrist_x = int(hand_landmarks.landmark[mp_hands.HandLandmark.WRIST].x * width)
            index_x = int(hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].x * width)

            # Calculate horizontal movement
            movement = index_x - wrist_x
            current_time = time.time()

            # Trigger swipe if cooldown passed
            if current_time - last_swipe_time > cooldown_duration:
                if movement > 80:
                    print("👉 Swipe Right - Next Slide")
                    pyautogui.press('right')
                    last_swipe_time = current_time
                elif movement < -80:
                    print("👈 Swipe Left - Previous Slide")
                    pyautogui.press('left')
                    last_swipe_time = current_time

            # Draw hand landmarks
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # Display the frame
    cv2.imshow("Hand Gesture Slide Controller", frame)

    # Exit loop on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
