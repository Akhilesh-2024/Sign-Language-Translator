<div align="center">

<img src="demo.png" width="100%" alt="Landing Page">

# 👐 Sign Language Translator

<strong>Bridge communication gaps with real-time sign recognition and sign-language output.</strong>

</div>

---

## 📌 About

This project is a Flask-based web application that helps translate between text and Indian Sign Language (ISL). It combines computer vision, machine learning, and interactive web interfaces to support three core use cases:

- Text-to-sign conversion for words and phrases
- Sign-to-text recognition using a live webcam
- Word-level sign detection from hand gestures

The system is designed to make communication easier for hearing-impaired users by providing visual sign-language outputs and real-time recognition powered by MediaPipe and TensorFlow.

---

## ✨ Features

- 📝 Convert text into sign-language output using animated GIFs and letter images
- 📷 Real-time sign-to-text recognition from webcam input
- 🧠 Word-level ISL detection using a trained deep learning model
- ⚡ Live video streaming inside the browser
- 🌐 Simple Flask-based web interface
- 🧩 Support for multiple modules: text input, webcam recognition, and word detection
- 📱 Responsive pages for desktop and mobile-friendly viewing

---

## 🧠 How It Works

### 1) Text to Sign
The app accepts a sentence or word, cleans the input, and tries to match it against:

- Prebuilt GIF assets in `static/ISL_Gifs`
- Individual alphabet image files in `static/letters`

If the exact word or phrase is not found, it falls back to letter-by-letter rendering.

### 2) Sign to Text
Using OpenCV + MediaPipe hand tracking, the webcam captures hand landmarks and feeds them into a TensorFlow model to predict a single alphabet character in real time.

### 3) Word Sign Detection
A separate model is used to recognize common ISL words and phrases from a live camera stream. It processes a short sequence of hand landmarks and predicts the most likely sign.

---

## 🛠️ Tech Stack

- Python
- Flask
- OpenCV
- MediaPipe
- TensorFlow / Keras
- NumPy
- Pandas
- scikit-learn
- Pillow
- SpeechRecognition
- EasyGUI

---

## 📁 Project Structure

```text
ISL - Sign Language Translator/
├── app.py
├── requirements.txt
├── README.md
├── static/
│   ├── ISL_Gifs/
│   ├── images/
│   ├── letters/
│   └── ...
├── templates/
│   ├── index.html
│   ├── sign2text.html
│   ├── text2sign.html
│   └── wordsign.html
├── sign2text/
│   ├── camera_stream.py
│   ├── dataset_keypoint_generation.py
│   ├── isl_detection.py
│   ├── model.h5
│   └── keypoint.csv
├── text2sign/
│   ├── main2.py
│   ├── ISL_Gifs/
│   ├── letters/
│   └── t2s/
├── word_level_Sign_language/
│   ├── extract_data.py
│   ├── hand_demo.py
│   ├── isl_model.h5
│   ├── realtime.py
│   ├── train_model.py
│   └── word_camera_stream.py
├── myenv/
└── ...
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have:

- Python 3.11
- A webcam for live sign recognition
- A browser to access the Flask app

### 1) Clone the Repository

```bash
git clone https://github.com/Akhilesh-2024/Sign-Language-Translator.git
cd Sign-Language-Translator-main
```

### 2) Create a Virtual Environment

```bash
python -3.11 -m venv myenv
```

On Windows:

```bash
myenv\Scripts\activate
```

On macOS/Linux:

```bash
source myenv/bin/activate
```

### 3) Install Dependencies

```bash
pip install -r requirements.txt
```

### 4) Run the Application

```bash
python app.py
```

Then open the app in your browser:

```text
http://127.0.0.1:5000/
```

---

## 🌐 Application Routes

The app exposes the following routes:

- `/` — Home page
- `/text2sign` — Convert text into sign-language output
- `/sign2text` — Real-time alphabet recognition from webcam
- `/wordsign` — Word-level sign detection from webcam

---

## 🧪 Usage Examples

### Text to Sign
1. Open the home page.
2. Click on the text-to-sign section.
3. Enter a word or phrase.
4. The page shows the matching sign GIF or letter sequence.

### Sign to Text
1. Open the sign-to-text page.
2. Position your hand in front of the webcam.
3. The system predicts the alphabet character live.

### Word Sign Detection
1. Open the word sign detection page.
2. Show a supported ISL word sign.
3. The app displays the detected word with confidence information.

---

## ⚠️ Notes

- This project depends on local model files such as `sign2text/model.h5` and `word_level_Sign_language/isl_model.h5`.
- Webcam access is required for real-time recognition features.
- The accuracy of recognition depends on lighting, camera quality, hand position, and model training quality.
- Some assets may need to be updated or supplemented for larger sign vocabularies.

---

## 🎯 Project Goal

The goal of this project is to create an accessible and educational sign-language translation platform that helps users understand and interact with Indian Sign Language using modern machine learning and web technologies.

---

## 🤝 Contributing

Contributions are welcome. You can:

- improve recognition models
- add more ISL words and gestures
- improve the UI and accessibility
- optimize webcam processing and stability

---

## 📜 License

This project is intended for educational and research purposes. Please check the repository license before production or commercial use.

---

<div align="center">

<strong>Made with ❤ for communication, accessibility, and assistive technology.</strong>

</div>
