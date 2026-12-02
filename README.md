# 🎓 Intelligent AI Attendance System

An end-to-end **AI-powered Attendance Management System** designed to automate classroom attendance using **Facial Recognition** and **Speaker Voice Verification**. The project consists of a responsive web **Landing Page** (Flask) and a full-featured **Attendance Application** (Streamlit) backed by **Supabase**.

---

## ✨ Key Features

### 👨‍🏫 For Teachers
- **Course & Subject Management:** Create subjects and manage student rosters effortlessly.
- **Easy Student Onboarding:** Share unique course enrollment links or QR codes with students.
- **Photo-Based Group Attendance:** Capture or upload a classroom photo—the AI automatically detects multiple faces and marks attendance in seconds.
- **Voice-Based Attendance:** Record or upload audio clips to verify student identities via speaker embeddings.
- **Real-Time Records & Analytics:** View, track, and manage stored attendance logs by date and subject.

### 👨‍🎓 For Students
- **Quick Self-Enrollment:** Register using a teacher's invite link or QR code by uploading facial photos and voice samples.
- **Student Dashboard:** Track personal attendance status across enrolled subjects.

---

## 🛠️ Tech Stack

| Layer | Technologies Used |
| :--- | :--- |
| **Main Application** | Python, Streamlit |
| **Landing Page** | Python, Flask, HTML5, CSS3, JavaScript |
| **Face Recognition AI** | OpenCV, Dlib, `face_recognition` |
| **Voice Verification AI** | PyTorch, Resemblyzer (Speaker Embeddings) |
| **Database & Storage** | Supabase (PostgreSQL) |
| **Deployment Ready** | Vercel (`vercel.json` included for landing page), Streamlit Community Cloud |

---

## 📂 Project Structure

```text
intelligent-ai-attendance-system/
├── ai-attendance-project-app-main/         # Core Streamlit AI Application
│   └── ai-attendance-project-app-main/
│       ├── app.py                          # Main Streamlit entry point
│       ├── requirements.txt                # App dependencies
│       └── src/
│           ├── components/                 # UI dialogs (enroll, voice/photo attendance, QR share)
│           ├── database/                   # Supabase config & database queries
│           ├── pipelines/                  # Face & Voice recognition AI pipelines
│           ├── screens/                    # Home, Teacher, and Student screens
│           └── ui/                         # Base layout and styling
│
├── ai-attendance-project-landing-main/     # Marketing & Portal Landing Page (Flask)
│   ├── app.py                              # Flask server entry point
│   ├── requirements.txt                    # Landing page dependencies
│   ├── static/                             # CSS, JS, fonts, and demo screenshots
│   ├── templates/                          # HTML templates (index.html)
│   └── vercel.json                         # Vercel deployment config
│
└── .gitignore                              # Ignores venv, cache, and secret keys
