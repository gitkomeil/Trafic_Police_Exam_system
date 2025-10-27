import re
from fpdf import FPDF
import os
import sys
import subprocess


def main():
    count = 1
    all_users = {}
    scores = {}
    while True:
        print("\nWelcome to Trafic Police website :)\n")
        print("1) Registration\n2) Login\n3) Exit")

        choice_1 = 0
        try:
            choice_1 = int(input("\nYour Choice: "))
        except ValueError:
            print("\nPlease Enter a number !")

        match choice_1:
            case 1:
                all_users = register_user(count, all_users)
                count += 1
                while True:
                    print("\n1) Start Exam\n2) See Report_Card\n3) See Certificate\n4) See User_Information\n5) Back")
                    choice_2 = 0

                    try:
                        choice_2 = int(input("\nYour Choice: "))
                    except ValueError:
                        print("Please Enter a number !")

                    match choice_2:
                        case 1:
                            creat_run_exam(all_users[f"{count - 1}"]["ID"], scores)
                            print(f"\n{scores}\n")
                        case 2:
                            show_result(scores)
                        case 3:
                            show_certificate(scores, all_users)
                        case 4:
                            show_user_information(all_users)
                        case 5:
                            break
                        case _:
                            print("Invalid input ! Try again\n")
            case 2:
                while True:
                    found = False
                    national_id = input("\nEnter your natioanl ID: ")
                    for key, info in all_users.items():
                        if info["ID"] == national_id:
                            found = True
                            if info["ID"] in scores:
                                menu_for_old_user(all_users, scores)
                            else:
                                menu_for_new_user(all_users, scores, info["ID"])
                            break
                    if found == False:
                        print("\nNot found!")
                    break
            case 3:
                print("Goodbye :)")
                break
            case _:
                print("\nInvalid input ! Try again")


def register_user(count, all_users):
    while True:
        print("\nPLEASE ANSWER TO FOLLOWING QUESTIONS\n")
        print("Document:\n>> Your Username can contain letters or numbers\n>> Your Password must contain letters and numbers and 8 characters\n>> PLease Eneter your number and national ID coructly.\n")

        while True:
            username = input("Username: ")
            if re.match(r"^[A-Za-z]+[0-9]*$", username):
                break
            else:
                print("Invalid input ! Try again\n")

        while True:
            password = input("Password: ")
            if re.match(r"^[A-Za-z\d]{8,}$", password):
                break
            else:
                print("Invalid input ! Try again\n")

        while True:
            found = False
            phone_number = input("Phone Number: ")
            if re.match(r"^09[0-9]{9}$", phone_number):
                for key, info in all_users.items():
                    if info["Ph"] == phone_number:
                        print("\nthis phone number is already exist\n")
                        found = True
                    else:
                        break
                if found == False:
                    break
            else:
                print("Invalid input ! Try again\n")

        while True:
            found = False
            national_ID = input("National ID: ")
            if re.match(r"^\d{10}$", national_ID):
                for key , info in all_users.items():
                    if info["ID"] == national_ID:
                        print("\nthis natioanl ID is already exist\n")
                        found = True
                    else:
                        break
                if found == False:
                    break
            else:
                print("Invalid input ! Try again\n")


        all_users[f"{count}"] = {
            "User" : username,
            "Pass" : password,
            "Ph" : phone_number,
            "ID" : national_ID
        }
        return all_users


def creat_run_exam(id, scores):
    score = 0
    questions = {
    1: {"question": "What does a red traffic light mean?",
        "A": "Go if the road is clear",
        "B": "Stop and wait until green",
        "C": "Slow down",
        "D": "Speed up quickly"},

    2: {"question": "What should you do when you see a 'STOP' sign?",
        "A": "Slow down slightly",
        "B": "Stop only if there’s traffic",
        "C": "Stop completely and check both sides",
        "D": "Honk and continue"},

    3: {"question": "What does a yellow traffic light mean?",
        "A": "Speed up to pass before red",
        "B": "Stop immediately",
        "C": "Prepare to stop if safe",
        "D": "Go, it means caution"},

    4: {"question": "When should you use your seatbelt?",
        "A": "Only on highways",
        "B": "At all times while driving",
        "C": "Only when driving fast",
        "D": "Only at night"},

    5: {"question": "What does a green traffic light mean?",
        "A": "Stop and wait",
        "B": "Go if the road is clear",
        "C": "Slow down and prepare to stop",
        "D": "Turn right only"},

    6: {"question": "What does a flashing red light mean?",
        "A": "Stop, then proceed when safe",
        "B": "Slow down and continue",
        "C": "It’s the same as a green light",
        "D": "Ignore and keep going"},

    7: {"question": "When approaching a pedestrian crossing, you should:",
        "A": "Speed up to pass before pedestrians",
        "B": "Stop and let pedestrians cross",
        "C": "Honk to warn pedestrians",
        "D": "Ignore pedestrians"},

    8: {"question": "What does a broken white line on the road mean?",
        "A": "No passing allowed",
        "B": "You may change lanes if it’s safe",
        "C": "You must stop",
        "D": "Pedestrian crossing ahead"},

    9: {"question": "When driving in fog, you should use:",
        "A": "High beam headlights",
        "B": "Low beam headlights",
        "C": "No lights",
        "D": "Hazard lights only"},

    10: {"question": "When parking uphill with a curb, you should turn your wheels:",
         "A": "Toward the curb",
         "B": "Straight ahead",
         "C": "Away from the curb",
         "D": "Any direction"},

    11: {"question": "You must not overtake another vehicle when:",
         "A": "The road has a single broken line",
         "B": "You are near or on a curve",
         "C": "The road is clear ahead",
         "D": "The vehicle ahead is slow"},

    12: {"question": "What should you do before changing lanes?",
         "A": "Just turn the steering wheel",
         "B": "Signal, check mirrors, and blind spot",
         "C": "Honk and move over",
         "D": "Speed up and move quickly"},

    13: {"question": "What does a blue road sign usually indicate?",
         "A": "Warning or caution",
         "B": "Mandatory instructions or information",
         "C": "Road work ahead",
         "D": "Stop immediately"},

    14: {"question": "If an emergency vehicle is approaching with sirens on, you should:",
         "A": "Continue driving normally",
         "B": "Pull over and stop safely",
         "C": "Speed up to get out of the way",
         "D": "Ignore it"},

    15: {"question": "When is it illegal to use a mobile phone while driving?",
         "A": "When using hands-free mode",
         "B": "At all times while holding the phone",
         "C": "When stopped at a red light",
         "D": "Never illegal"},

    16: {"question": "What should you do if your tire bursts while driving?",
         "A": "Brake hard immediately",
         "B": "Hold the steering wheel firmly and slow down gradually",
         "C": "Turn quickly off the road",
         "D": "Accelerate to control the car"},

    17: {"question": "What is the main purpose of traffic signs?",
         "A": "To confuse drivers",
         "B": "To provide safety and direction",
         "C": "To slow down traffic",
         "D": "To decorate roads"},

    18: {"question": "What should you do when entering a roundabout?",
         "A": "Stop and wait for a signal",
         "B": "Give way to vehicles already in the roundabout",
         "C": "Enter quickly without checking",
         "D": "Turn left immediately"},

    19: {"question": "What does a triangle-shaped sign indicate?",
         "A": "Warning or caution ahead",
         "B": "Mandatory instruction",
         "C": "Information sign",
         "D": "Parking zone"},

    20: {"question": "What is the safest way to approach a yellow pedestrian crossing light?",
         "A": "Speed up to cross quickly",
         "B": "Stop if it’s safe to do so",
         "C": "Ignore and continue driving",
         "D": "Honk to warn pedestrians"}
    }
    answers = {
    1: "B",
    2: "C",
    3: "C",
    4: "B",
    5: "B",
    6: "A",
    7: "B",
    8: "B",
    9: "B",
    10: "C",
    11: "B",
    12: "B",
    13: "B",
    14: "B",
    15: "B",
    16: "B",
    17: "B",
    18: "B",
    19: "A",
    20: "B"
    }

    for number, info in questions.items():
        print(f"\nquestion {number} : {info['question']}\n")
        print(f"A. {info['A']}")
        print(f"B. {info['B']}")
        print(f"C. {info['C']}")
        print(f"D. {info['D']}\n")
        while True:
            user_answer = input("Enter your answer: ").strip().upper()
            if re.match("^[ABCD]$", user_answer):
                if user_answer == answers[number]:
                    score += 1
                break
            else:
                print("\nInvalid input !\n")

    scores[f"{id}"] = score
    return scores, score


def menu_for_old_user(all_users, scores):
    while True:
        print("\n1) See Result\n2) See Certificate\n3) See User_Information\n4) Back")
        choice_2 = 0

        try:
            choice_2 = int(input("Your Choice: "))
        except ValueError:
            print("Please Enter a number !")

        match choice_2:
            case 1:
                show_result(scores)
            case 2:
                show_certificate(scores, all_users)
            case 3:
                show_user_information(all_users)
            case 4:
                break
            case _:
                print("Invalid input ! Try again\n")


def menu_for_new_user(all_users, scores, user_id):
    while True:
        print("\n1) Start Exam\n2) See Result\n3) See Certificate\n4) See User_Information\n5) Back")
        choice_2 = 0

        try:
            choice_2 = int(input("Your Choice: "))
        except ValueError:
            print("Please Enter a number !")

        match choice_2:
            case 1:
                creat_run_exam(user_id, scores)
                print(f"\n{scores}\n")
            case 2:
                show_result(scores)
            case 3:
                show_certificate(scores, all_users)
            case 4:
                show_user_information(all_users, all_users)
            case 5:
                break
            case _:
                print("Invalid input ! Try again\n")


def show_result(scores):
    national_ID = input("\nEnter your ID: ")
    if national_ID in scores:
        print(f"\nYour score is : {scores[national_ID]}")
        print("To see your Certificate, please choose 'See Certificate' from the menue")
    else:
        print("\nYou did not take the test!")


def show_certificate(scores, all_users):
    user_id = input("\nEnter your ID: ")
    if user_id not in scores:
        print("\nYou did not take the test!")
    else:
        for key, info in all_users.items():
            if user_id in info.values():
                for k in scores:
                    if k == user_id:
                        if scores[k] >= 17:
                            pdf = FPDF(orientation="P", unit="mm", format="A4")
                            pdf.add_page()
                            pdf.image("accept.png",  x=0, y=0, w=210, h=297)
                            pdf.set_font("Helvetica", "B", 20)
                            pdf.text(120, 140, info["User"])
                            pdf.text(120, 162, info["Ph"])
                            pdf.text(100, 185.5, info["ID"])
                            pdf.set_text_color(0,200,0)
                            pdf.text(80, 206, "Accept")
                            filename = f"accepted_{info['User']}.pdf"
                            pdf.output(filename)
                            if sys.platform == "win32":
                                os.startfile(filename)
                            elif sys.platform == "darwin":
                                subprocess.run(["open", filename])
                            else:
                                print("📁 CS50 environment detected — please download the file manually.")
                                print(f"➡ Right-click on {filename} in the file list and choose 'Download'.")

                        else:
                            pdf = FPDF(orientation="P", unit="mm", format="A4")
                            pdf.add_page()
                            pdf.image("accept.png",  x=0, y=0, w=210, h=297)
                            pdf.set_font("Helvetica", "B", 20)
                            pdf.text(120, 140, info["User"])
                            pdf.text(120, 162, info["Ph"])
                            pdf.text(100, 185.5, info["ID"])
                            pdf.set_text_color(200,0,0)
                            pdf.text(80, 206, "rejected")
                            filename = f"accepted_{info['User']}.pdf"
                            pdf.output(filename)
                            if sys.platform == "win32":
                                os.startfile(filename)
                            elif sys.platform == "darwin":
                                subprocess.run(["open", filename])
                            else:
                                print("📁 CS50 environment detected — please download the file manually.")
                                print(f"➡ Right-click on {filename} in the file list and choose 'Download'.")


def show_user_information(all_users):
    user_national_ID = input("\nEnter your ID: ")
    found = False
    for key, info in all_users.items():
        if info["ID"] == user_national_ID:
            print("\nUSER INFORMATION:\n")
            for user_key, user_value in info.items():
                print(f"{user_key} : {user_value}")
                found = True
            break
    if found == False:
        print("\nThis ID does not exist\n")


if __name__ == "__main__":
    main()
