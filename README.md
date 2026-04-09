# 🧤 BioFlex: Smart Rehabilitation Glove using IoT & Machine Learning

> An intelligent, low-cost rehabilitation system designed to assist individuals with cerebral palsy by measuring muscle spasticity and providing adaptive motor assistance in real time.

---

## 🚀 Overview

BioFlex is a smart rehabilitation glove that integrates **flex sensors, IoT microcontrollers, and machine learning** to monitor finger movements and quantify spasticity using clinically accepted scales.

The system maps sensor data to:
- **Modified Ashworth Scale (MAS)**
- **Tardieu Scale**

and provides **real-time corrective actuation** using servo motors — combining sensing, AI-based analysis, and actuation into a closed-loop rehabilitation solution.

---

## 🎯 Key Features

| Feature | Description |
|---|---|
| 🖐️ Motion Tracking | Flex sensor-based hand and finger movement detection |
| 📊 Spasticity Assessment | Real-time MAS & Tardieu scale mapping |
| 🤖 Machine Learning | Random Forest model for intelligent spasticity prediction |
| 🔁 Hybrid Decision Making | Rule-based + ML-based dual prediction pipeline |
| ⚙️ Actuation | Servo motor-driven finger assistance and correction |
| 📡 Connectivity | ESP32 + Arduino UNO integrated system |
| 💰 Accessibility | Low-cost, portable design for real-world deployment |

---

## 🧠 System Architecture

```
Flex Sensors → ESP32 → Data Processing → MAS/Tardieu Mapping → Arduino → Servo Motors → Finger Actuation
```

The system uses a **hybrid architecture** combining IoT sensing and AI-driven decision-making:

```
┌─────────────────┐     ┌─────────────┐     ┌──────────────────┐
│  Flex Sensors   │────▶│    ESP32    │────▶│ Data Processing  │
│  (5 per finger) │     │ (WiFi + ADC)│     │ (Normalization)  │
└─────────────────┘     └─────────────┘     └────────┬─────────┘
                                                      │
                              ┌───────────────────────┼────────────────┐
                              ▼                       ▼                │
                    ┌─────────────────┐   ┌───────────────────┐       │
                    │  Rule-Based     │   │  ML Model         │       │
                    │  Threshold Map  │   │  (Random Forest)  │       │
                    └────────┬────────┘   └────────┬──────────┘       │
                             └──────────┬──────────┘                  │
                                        ▼                             │
                              ┌──────────────────┐                    │
                              │  MAS / Tardieu   │                    │
                              │  Score Output    │                    │
                              └────────┬─────────┘                    │
                                       ▼
                              ┌──────────────────┐
                              │  Arduino UNO     │
                              │  + Servo Motors  │
                              └──────────────────┘
```

---

## ⚙️ Hardware Components

| Component | Details |
|---|---|
| **ESP32** | Main microcontroller for data acquisition & WiFi |
| **Arduino UNO** | Servo motor controller |
| **Flex Sensors** | 5 sensors (one per finger) to measure bend angle |
| **SG90 Servo Motors** | Provide assistive finger actuation |
| **3D Printed Glove** | Custom exoskeleton structure |
| **String & Pulley** | Mechanical transmission for finger motion |

---

## 🧠 Methodology

### 🔹 1. Data Processing
- Sensor calibration using **min-max normalization**
- Conversion of raw ADC readings to **percentile values (0–100%)**

### 🔹 2. Spasticity Estimation
- **Rule-based mapping** using predefined clinical thresholds
- **Machine Learning** — Random Forest classifier trained on **10,000 synthetic samples**

### 🔹 3. Clinical Scale Mapping

| Scale | Range | Description |
|---|---|---|
| Modified Ashworth Scale (MAS) | 0 – 4 | Muscle tone / resistance to passive movement |
| Tardieu Scale | 0 – 5 | Velocity-dependent spasticity measurement |

### 🔹 4. Actuation Strategy
- Servo motors adjust **position and torque** based on predicted severity
- System provides **assistive** (low spasticity) or **corrective** (high spasticity) finger movement
- Dynamically adapts assistance in real time

---

## 📊 Results

- ✅ Accurate spasticity estimation from raw sensor data
- ✅ Real-time feedback loop with sub-second actuation latency
- ✅ Improved rehabilitation support compared to passive glove solutions
- ✅ ML model achieved high classification accuracy on test set

---

## 📂 Project Structure

```
BL.EN.U4CSE22009_team_7/
│
├── code/
│   ├── Ardiuno Ide/              # Arduino firmware for servo control
│   ├── ml/                       # Machine learning model & training scripts
│   └── web_app_for real_time monitoring/  # Real-time monitoring dashboard
│
├── photos/                       # Hardware and prototype images
├── ppt/                          # Presentation slides
├── report/                       # Project report
├── video/                        # Demo videos
└── README.md
```

---

## ▶️ Future Scope

- 🔌 Integration with **EMG (Electromyography) sensors** for muscle signal detection
- 🧬 **LSTM-based temporal modeling** for movement pattern recognition
- 📱 **Mobile app** for remote monitoring and therapy tracking
- 🏥 **Clinical validation** with real patients in controlled environments
- ☁️ **Cloud dashboard** for physiotherapist monitoring and logging

---

## 🛠️ Tech Stack

![ESP32](https://img.shields.io/badge/Hardware-ESP32-blue?style=flat-square)
![Arduino](https://img.shields.io/badge/Hardware-Arduino_UNO-teal?style=flat-square)
![Python](https://img.shields.io/badge/Language-Python-yellow?style=flat-square)
![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-orange?style=flat-square)
![C++](https://img.shields.io/badge/Firmware-C%2B%2B-blue?style=flat-square)

---

## 👨‍💻 Author

**Aditya Elango**  
Team 7 — BL.EN.U4CSE22009  
Department of Computer Science & Engineering

---

*BioFlex — Bridging the gap between technology and accessible rehabilitation.*
