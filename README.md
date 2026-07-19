# 🤖 TinyML-Based Human Activity Recognition on Embedded Devices

> 🚀 **An Edge AI solution that performs real-time Human Activity Recognition (HAR) directly on an ESP32 using TinyML—eliminating cloud dependency for faster, private, and efficient inference.**

---

# 📖 Overview

**TinyML-Based Human Activity Recognition on Embedded Devices** is an intelligent **Edge AI** project that performs **real-time Human Activity Recognition (HAR)** using **Tiny Machine Learning (TinyML)** on an **ESP32 microcontroller**.

Unlike conventional cloud-based HAR systems, this project executes the machine learning model **directly on the embedded device**, enabling **offline inference**, **low latency**, **enhanced privacy**, and **reduced power consumption**.

The system recognizes human activities locally and displays the prediction instantly. It also includes a **Drowsiness Detection Mode**, demonstrating how multiple TinyML models can efficiently run on resource-constrained embedded hardware.

✨ **Key Highlights**

* ⚡ Real-time Edge AI inference
* 🌐 Minimal cloud & internet dependency
* 🔒 Privacy-first processing
* 🔋 Low power consumption
* 📶 Works even with limited or no internet

---

# 🎯 Objectives

* 🎯 Develop a real-time Human Activity Recognition (HAR) system using TinyML
* 🧠 Deploy a machine learning model on an ESP32
* ⚡ Perform ultra-fast on-device inference
* 🔋 Minimize memory usage and power consumption
* 🌍 Demonstrate practical Edge AI applications

---

# ✨ Features

* 🤖 Real-time Human Activity Recognition
* 🧠 TinyML model deployed on ESP32
* ⚡ Edge AI inference
* 🌐 Reduced cloud dependency
* ⏱️ Low-latency prediction
* 🔋 Energy-efficient operation
* 📺 LCD activity display
* 🔔 Buzzer alerts
* ⚙️ Relay control support
* 📡 Wi-Fi & Bluetooth connectivity
* ☁️ Adafruit IO integration
* 😴 Drowsiness Detection Mode
* 📦 Compact embedded solution

---

# 🛠 Technologies Used

## 💻 Hardware

* 📟 ESP32 Development Board
* 🖥️ 16×2 LCD Display
* ⚙️ Relay Module
* 🔔 Buzzer
* 🔋 Power Supply
* 📈 Activity Sensor

## 💾 Software

* 🐍 Python
* 💻 Arduino IDE
* ⚙️ Arduino C/C++
* 🧠 TensorFlow Lite for Microcontrollers
* ☁️ Adafruit IO
* 🐙 Git & GitHub

---

# ⚙️ Working Principle

```text
📊 Sensor Data
      │
      ▼
🧹 Data Preprocessing
      │
      ▼
🧠 TinyML Model (ESP32)
      │
      ▼
🎯 Activity Prediction
      │
      ├────────► 📺 LCD Display
      ├────────► 🔔 Buzzer Alert
      ├────────► ⚙️ Relay Control
      └────────► ☁️ Adafruit IO (Optional)
```

### 🔄 Workflow

1. 📊 Sensor data is collected.
2. 🧹 Data is preprocessed.
3. 🧠 TinyML model performs inference.
4. 🎯 Human activity is classified.
5. 📺 Result is displayed on LCD.
6. 🔔 Alerts or relay actions are triggered.
7. ☁️ Data can optionally be uploaded to Adafruit IO.

> 💡 Since inference runs directly on the ESP32, the system continues to work even without continuous internet connectivity.

---

# 🧠 Machine Learning Workflow

* 📥 Data Collection
* 🧹 Data Preprocessing
* 📊 Feature Extraction
* 🐍 Model Training
* 📈 Model Evaluation
* 🔄 TensorFlow Lite Conversion
* 📦 TinyML Deployment
* ⚡ Real-Time Inference

---

# 🚶 Human Activities Recognized

* 🪑 Sitting
* 🧍 Standing
* 🚶 Walking

---

# 😴 Additional Detection Mode

## Drowsiness Detection

The project can also classify:

* 😊 Normal
* 😴 Drowsy

This demonstrates the capability of TinyML to execute multiple lightweight AI models efficiently on embedded devices.

---

# 🌍 Applications

* 🏥 Smart Healthcare
* 💪 Fitness Tracking
* 👴 Elderly Care
* ❤️ Patient Monitoring
* 🏠 Smart Homes
* ⌚ Wearable Devices
* 🏭 Industrial Safety
* 🌐 IoT Edge Devices
* 🎓 Research & Education

---

# ✅ Advantages

* ⚡ Fast real-time inference
* 🌐 Offline operation
* 🔋 Low power consumption
* 💾 Low memory footprint
* 🔒 Better privacy
* 💰 Cost-effective
* 📈 Easily scalable
* 🤖 Optimized for Edge AI

---

# 🚀 Future Enhancements

* 🏃 Detect Running
* 🪜 Stair Climbing Detection
* 🚨 Fall Detection
* 📱 Mobile Application
* ☁️ Advanced Cloud Dashboard
* 🔋 Battery-powered Wearable
* 🔄 OTA Firmware Updates
* 📊 Multi-sensor Fusion
* 🎙️ Voice Notifications
* 🏥 Healthcare Platform Integration

---

# 📂 Project Structure

```text
TinyML-Human-Activity-Recognition/
│
├── 📁 Arduino_Code/
├── 📁 TinyML_Model/
├── 📁 Python_Training/
├── 📁 Dataset/
├── 📁 Images/
├── 📁 Documentation/
├── 📄 README.md
└── 📜 LICENSE
```

---

# 📚 Learning Outcomes

This project strengthened my knowledge in:

* 🧠 TinyML
* 🤖 Embedded Systems
* ⚡ Edge AI
* 📟 ESP32 Programming
* 🧩 TensorFlow Lite Micro
* 💻 Arduino Development
* ⚙️ Embedded C/C++
* 🐍 Python for Machine Learning
* ☁️ IoT Integration
* 🚀 Real-Time AI Deployment

---

# 🎯 Conclusion

This project demonstrates how **TinyML** enables intelligent decision-making directly on embedded devices by combining **Machine Learning** with **Edge Computing**. By performing **real-time Human Activity Recognition** and **Drowsiness Detection** on the **ESP32**, the system delivers **fast, efficient, secure, and privacy-preserving AI inference** without relying on continuous cloud connectivity.

⭐ If you found this project useful, don't forget to **Star ⭐ the repository** and contribute to make Edge AI even smarter!
