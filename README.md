#  Virtual AI Assistant (Python + Tkinter)

A desktop-based voice-controlled AI assistant built using Python.  
The assistant can recognize speech, respond using text-to-speech, fetch real-time weather data, open websites, and perform basic automation tasks through a GUI interface.

---

## 🚀 Features

- 🎤 Speech Recognition (Google Speech API via SpeechRecognition)
- 🔊 Text-to-Speech Response (pyttsx3)
- 🌤️ Real-time Weather Information (OpenWeatherMap API)
- 🌐 Open Websites (YouTube, Google, Gaana)
- ⏰ Current Time Announcement
- 🖥️ Interactive Tkinter GUI
- 🧠 Command-based Action Processing Engine

---

## 🏗️ Project Architecture

The project follows a modular design approach:

### 🔹 Architecture Breakdown

- **GUI Layer (`gui.py`)
  - Handles user interaction
  - Connects user input to processing engine

- **Processing Layer (`action.py`)
  - Interprets user commands
  - Routes actions to appropriate modules
  - Manages automation logic

- **Input Layer (`speech_to_text.py`)
  - Captures microphone input
  - Converts speech into text using Google Speech Recognition

- **Output Layer (`text_to_speech.py`)
  - Converts text responses into spoken output using pyttsx3

- **External Service Layer (`weather.py`)
  - Fetches real-time weather data using OpenWeatherMap API

---

## 🛠️ Technologies Used

- Python
- Tkinter (GUI)
- SpeechRecognition
- pyttsx3
- OpenWeatherMap API
- Requests
- Pillow (Image Handling)
- Webbrowser module

---

