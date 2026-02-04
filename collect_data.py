import cv2
import mediapipe as mp
import math
import csv

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
cap = cv2.VideoCapture(0)

LABEL = "squat"   # CHANGE this for each exercise you record

file = open("exercise_data.csv", "a", newline="")
writer = csv.writer(file)

def angle(a,b,c):
    ba=(a[0]-b[0],a[1]-b[1])
    bc=(c[0]-b[0],c[1]-b[1])
    return math.degrees(math.acos(
        (ba[0]*bc[0]+ba[1]*bc[1])/(math.hypot(*ba)*math.hypot(*bc)+1e-6)
    ))

while True:
    ok,frame=cap.read()
    if not ok: break

    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    res=pose.process(rgb)

    if res.pose_landmarks:
        lm=res.pose_landmarks.landmark
        h,w,_=frame.shape
        def p(i): return int(lm[i].x*w),int(lm[i].y*h)

        rh,rk,ra=p(24),p(26),p(28)
        lh,lk,la=p(23),p(25),p(27)
        rs,re,rw=p(12),p(14),p(16)
        ls,le,lw=p(11),p(13),p(15)

        knee=(angle(rh,rk,ra)+angle(lh,lk,la))/2
        elbow=(angle(rs,re,rw)+angle(ls,le,lw))/2
        hip_drop=abs(rh[1]-lh[1])

        writer.writerow([knee,elbow,hip_drop,LABEL])

    cv2.imshow("Recording",frame)
    if cv2.waitKey(1)&0xFF==27: break

cap.release()
file.close()
cv2.destroyAllWindows()
