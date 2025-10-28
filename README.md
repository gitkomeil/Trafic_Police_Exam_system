<<<<<<< HEAD
# Traffic Police Exam System 
## Video Demo: <URL HERE>
## Description:

This is a simple Python console project that simulates an online exam system for the Traffic Police Department.  
Users can register, log in, take an exam, view their score, and receive a certificate (PDF format).

## Features

- User registration and login  
- Validation for username, password, phone number, and national ID  
- 20 multiple-choice traffic exam questions  
- Automatic score calculation  
- Certificate generation in PDF format (Accepted / Rejected)  
- Simple CLI menu navigation  

## Technologies Used

- **Python 3**
- **fpdf** → For creating PDF certificates  
- **re (Regex)** → For input validation  
- **pytest** → For unit testing  
- **os** → For file handling  

## How to Run 

1. Make sure Python 3 is installed on your system.  
2. Install the required library:
   pip install fpdf
   pip install pytest
3. Run the main program:
   python project.py
4. Run the tests:
   pytest test_project.py

## Get Certificate

After completing the exam:
   If your score ≥ 17 => you’ll receive an Accepted certificate
   Otherwise => a Rejected certificate
Both are generated as PDF files using fpdf.


## Project Structure

project-folder/
│
├── project.py            
├── test_project.py       
├── accept.png         
└── README.md          

## Author

Created by Ali Arezoomandi , Komeil Ahankoobi 
=======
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
>>>>>>> 0e3bf2700d286a76cc541342ecd391802879bf88
