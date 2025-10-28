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