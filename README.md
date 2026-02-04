# 🏋️ Bheema AI – Real-Time Exercise Detection System

Bheema AI is a real-time computer vision fitness engine that uses human pose estimation and biomechanical angle analysis to detect exercises and count repetitions accurately through a webcam.

Unlike traditional ML-based systems, this project uses physics-based joint angle logic for high accuracy, low latency, and zero training data.

---

## 🚀 Features (Current)

✅ Real-time human pose detection using MediaPipe  
✅ Joint angle computation (knees, hips, torso, elbows)  
✅ Smart squat detection with rep counting  
✅ Motion stage control (prevents false counts)  
✅ Live visual skeleton tracking  
✅ Runs fully offline  

---

## 🧠 Technical Complexity

This project combines:

• Real-time Computer Vision  
• Human Pose Estimation  
• Trigonometric joint angle calculation  
• Motion state machines for rep detection  
• Noise handling through threshold logic  

Key challenges solved:
- Preventing false positives  
- Handling partial movements  
- Averaging multi-joint motion  
- Real-time performance optimization  

This mimics how professional sports motion tracking systems work.

---

## 📦 Requirements

Python 3.9 – 3.11 recommended

Install dependencies:

```bash
pip install mediapipe==0.10.9 opencv-python numpy

=>Current Supported Exercise

• Squats (full depth detection)

=>Future Roadmap

Planned upgrades:
Push-up detection
Lunges
Sit-ups
Jumping jacks
Plank time tracking
Automatic exercise recognition
Form correction feedback
Calorie estimation
Workout analytics dashboard
Mobile app integration

=>Long-term goal:
Build a full AI personal fitness coach.

=>Architecture Overview

Webcam → Pose Estimation → Angle Engine → Motion Logic → Rep Counter → Visual Feedback



