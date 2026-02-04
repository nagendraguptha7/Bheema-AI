import cv2
import mediapipe as mp
import numpy as np

# ---------- Pose Setup ----------
mp_pose = mp.solutions.pose
mp_draw = mp.solutions.drawing_utils
pose = mp_pose.Pose()

# ---------- Angle Function ----------
def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - \
              np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = abs(radians*180/np.pi)

    if angle > 180:
        angle = 360 - angle

    return angle

# ---------- Camera ----------
cap = cv2.VideoCapture(0)

squat_count = 0
stage = "up"

while cap.isOpened():
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = pose.process(rgb)

    if results.pose_landmarks:
        lm = results.pose_landmarks.landmark

        # Get joint coordinates
        hipL = [lm[mp_pose.PoseLandmark.LEFT_HIP.value].x,
                lm[mp_pose.PoseLandmark.LEFT_HIP.value].y]
        kneeL = [lm[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
                 lm[mp_pose.PoseLandmark.LEFT_KNEE.value].y]
        ankleL = [lm[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
                   lm[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]

        hipR = [lm[mp_pose.PoseLandmark.RIGHT_HIP.value].x,
                lm[mp_pose.PoseLandmark.RIGHT_HIP.value].y]
        kneeR = [lm[mp_pose.PoseLandmark.RIGHT_KNEE.value].x,
                 lm[mp_pose.PoseLandmark.RIGHT_KNEE.value].y]
        ankleR = [lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x,
                   lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y]

        shoulder = [lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                    lm[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]

        # Calculate angles
        knee_left = calculate_angle(hipL, kneeL, ankleL)
        knee_right = calculate_angle(hipR, kneeR, ankleR)
        knee_avg = int((knee_left + knee_right) / 2)

        torso = calculate_angle(shoulder, hipL, kneeL)

        # ---------- Squat Logic ----------
        if knee_avg < 100:
            stage = "down"

        if knee_avg > 160 and stage == "down":
            squat_count += 1
            stage = "up"

        # ---------- Display ----------
        cv2.putText(frame, f"Knee: {knee_avg}", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
        cv2.putText(frame, f"Torso: {int(torso)}", (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
        cv2.putText(frame, f"Squats: {squat_count}", (20,130),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),3)
        cv2.putText(frame, f"Stage: {stage}", (20,180),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),2)

        mp_draw.draw_landmarks(frame, results.pose_landmarks,
                               mp_pose.POSE_CONNECTIONS)

    cv2.imshow("Bheema AI - Angle Engine", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
