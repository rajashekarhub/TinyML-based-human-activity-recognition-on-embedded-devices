#use this scripts in terminal for environment and setup
#python -m venv venv
#venv\Scripts\activate
#pip install opencv-python mediapipe numpy pyserial

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import serial
import time
import math

# ================= CONFIG =================
IP_CAM_URL = "http://enter URL "  # 0 = webcam OR "http://192.168.x.x:8080/video"

FACE_MODEL = "face_landmarker.task"
POSE_MODEL = "pose_landmarker.task"

# SERIAL (ESP32)
ser = serial.Serial('COM7', 115200)  # Windows: COM5
time.sleep(2)

EAR_THRESHOLD = 0.22
EAR_CONSEC_FRAMES = 3
MAR_THRESHOLD = 0.6
drowsy = False
drowsy_start_time = None
DROWSY_TIME = 0.3   # seconds
# ================= INIT =================
face_detector = vision.FaceLandmarker.create_from_options(
    vision.FaceLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=FACE_MODEL),
        running_mode=vision.RunningMode.IMAGE,
        num_faces=1
    )
)

pose_detector = vision.PoseLandmarker.create_from_options(
    vision.PoseLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=POSE_MODEL),
        running_mode=vision.RunningMode.IMAGE,
        num_poses=1
    )
)

# ================= UTILS =================
def dist(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))

def EAR(pts):
    return (dist(pts[1], pts[5]) + dist(pts[2], pts[4])) / (2.0 * dist(pts[0], pts[3]) + 1e-6)

def MAR(top, bottom, left, right):
    return dist(top, bottom) / (dist(left, right) + 1e-6)

def angle(a, b, c):
    ba = np.array(a) - np.array(b)
    bc = np.array(c) - np.array(b)
    cos = np.dot(ba, bc) / (np.linalg.norm(ba)*np.linalg.norm(bc)+1e-6)
    return np.degrees(np.arccos(np.clip(cos, -1.0, 1.0)))

# ================= MAIN =================
cap = cv2.VideoCapture(IP_CAM_URL)

blink_count = 0
ear_frames = 0
hip_history = []

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.resize(frame, (1280, 720))
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    overlay = frame.copy()
    data_panel = np.zeros((300, 400, 3), dtype=np.uint8)

    face_detected = False

    # ================= FACE =================
    face_result = face_detector.detect(mp_image)

    if face_result.face_landmarks:
        face_detected = True
        pts = [(int(p.x*w), int(p.y*h)) for p in face_result.face_landmarks[0]]

        for p in pts[::20]:
            cv2.circle(overlay, p, 2, (0,255,0), -1)

        left_eye = [pts[i] for i in [33,160,158,133,153,144]]
        right_eye = [pts[i] for i in [362,385,387,263,373,380]]

        ear = (EAR(left_eye) + EAR(right_eye)) / 2

        if ear < EAR_THRESHOLD:
            ear_frames += 1
        else:
            if ear_frames >= EAR_CONSEC_FRAMES:
                blink_count += 1
            ear_frames = 0

        mar = MAR(pts[13], pts[14], pts[78], pts[308])
        mouth_open = mar > MAR_THRESHOLD

        # DROWSINESS LOGIC
        # drowsy = ear < 0.22 or mouth_open == True
        if ear < 0.22 or mouth_open:

                if drowsy_start_time is None:
                    drowsy_start_time = time.time()

                if time.time() - drowsy_start_time >= DROWSY_TIME:
                    drowsy = True
                    state = "DROWSY"
                else:
                    drowsy = False
                    state = "NORMAL"

        else:
            drowsy = False
            state = "NORMAL"
            drowsy_start_time = None

        # state = "DROWSY" if drowsy else "ALERT"

        # SERIAL SEND
        data = f"FACE,{state},{drowsy}\n"
        ser.write(data.encode())

        # UI
        cv2.putText(overlay, "FACE MODE", (10,30), 0, 1, (0,255,0),2)
        cv2.putText(data_panel, f"MODE: FACE", (20,40), 0, 1, (0,255,0),2)
        cv2.putText(data_panel, f"STATE: {state}", (20,100), 0, 0.8, (255,255,255),2)

    # ================= POSE =================
    else:
        pose_result = pose_detector.detect(mp_image)

        if pose_result.pose_landmarks:
            pts = [(int(p.x*w), int(p.y*h)) for p in pose_result.pose_landmarks[0]]

            for p in pts[::10]:
                cv2.circle(overlay, p, 3, (255,0,0), -1)

            hip = ((pts[23][0]+pts[24][0])//2, (pts[23][1]+pts[24][1])//2)
            hip_history.append(hip)

            if len(hip_history) > 10:
                hip_history.pop(0)

            speed = dist(hip_history[-1], hip_history[0]) if len(hip_history)>1 else 0
            knee = angle(pts[23], pts[25], pts[27])

            if knee < 140:
                state = "SITTING"
            elif speed < 20:
                state = "STANDING"
            elif speed > 20 and speed < 50:
                state = "WALKING"
            # else:
            #     state = "RUNNING"

            # SERIAL SEND
            data = f"POSE,{state},False\n"
            ser.write(data.encode())

            cv2.putText(overlay, f"POSE: {state}", (10,30), 0, 1, (255,0,0),2)
            cv2.putText(data_panel, f"MODE: POSE", (20,40), 0, 1, (255,0,0),2)
            cv2.putText(data_panel, f"STATE: {state}", (20,100), 0, 0.8, (255,255,255),2)
            # cv2.putText(data_panel, f"Speed: {speed:.2f}", (20,140), 0, 0.8, (255,255,255),2)
            # cv2.putText(data_panel, f"Knee: {knee:.2f}", (20,180), 0, 0.8, (255,255,255),2)

    cv2.imshow("Overlay", overlay)
    cv2.resizeWindow("Overlay", 1280, 720)
    cv2.imshow("Data Panel", data_panel)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()