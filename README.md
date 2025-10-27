# 🚓 Traffic Police Exam System

## 🎬 Video Demo

<https://youtu.be/lKVgzLET3Cg>

## 📝 Description

This is a Python console application that simulates an online exam system for the Traffic Police Department.

Users can:

* Register with username, password, phone number, and national ID
* Log in and take a 20-question multiple-choice traffic exam
* See their score and generate a PDF certificate indicating "Accepted" ✅ or "Rejected" ❌ depending on performance

The system automatically validates inputs, calculates scores, and provides a simple CLI menu for navigation.
This project also includes unit tests to ensure main functionalities work correctly.

---

## ✨ Features

* 👤 User registration and login
* ✅ Validation for username, password, phone number, and national ID
* 📋 20 multiple-choice traffic exam questions
* 🧮 Automatic score calculation
* 🏆 Certificate generation in PDF format (Accepted / Rejected)
* 🎮 Simple CLI menu navigation

---

## 🛠️ Technologies Used

* Python 3 🐍
* fpdf – For creating PDF certificates 📄
* re (Regex) – For input validation 🔍
* pytest – For unit testing 🧪
* os – For file handling and interacting with the OS 💻
* subprocess – For running system commands (e.g., opening PDFs) ⚡

---

## 🚀 Installation & Usage

1. Make sure Python 3 is installed on your system.
2. Install required libraries:

      pip install fpdf
   pip install pytest
   
3. Run the main program:

      python project.py
   
4. Run the tests:

      pytest test_project.py
   

---

## 📊 Exam Rules

* After completing the exam:

  * Score ≥ 17 → Accepted certificate ✅
  * Score < 17 → Rejected certificate ❌
* Both certificates are generated as PDF files using fpdf.

---

## 📂 Project Structure

project-folder/
│
├── project.py
├── test_project.py
├── accept.png
└── README.md

---

## 🖊️ Author

Created by Ali Arezoomandi & Komeil Ahankoobi
