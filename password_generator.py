import random
import string
import os
from datetime import datetime

def generatePassword(length=8):

    #mandaratory characters
    upper=random.choice(string.ascii_uppercase)
    lower=random.choice(string.ascii_lowercase)
    char=random.choice(string.punctuation)
    digit=random.choice(string.digits)

    #remaining random characters
    re_length=length-4
    all_char=all_char=string.ascii_letters+string.digits+string.punctuation
    remaining=""
    for i in range(re_length):
        remaining+=(random.choice(all_char))

    final_password=upper+lower+char+digit+remaining

    print("✅ Password created successfully.")
    print(savePassword(final_password))

def savePassword(final_password):
    choice=input(" 🗃️ Do you want to save the password in a file? (Y/N): ").strip().upper()
    if choice=="Y":
        file_path=input("Enter file name: (e.g. password.txt) ").strip()
        if not file_path:
            file_path="password.txt" #default file name
        mode = 'a' if os.path.exists(file_path) else 'w' #append if file exists, else create a new file
        now = datetime.now()
        time = now.strftime("%A, %B %d, %Y %I:%M %p") # Format the current date and time as: Weekday, Month Day, Year Hour:Minute AM/PM

        # save the password to he file
        with open(file_path, mode) as f:
            f.write('\n'+"Date & Time: " + time )
            f.write('\n'+"Password: " + final_password)
        print(f"✅Password saved successfully in {file_path} file ")

    else:
        print("Password:", final_password)
    return f"Thank you for using the password generator!"



choose=str(input("Do you want to choose specific length of the password? (Y/N): ")).strip().upper()
if choose=="Y":
    length=int(input("Enter the length: "))

    #taking input again if length entered is less than or equal to 4
    while True:
        if length<=4:
            length=int(input("For strong password, length should be greater 4. Kindly enter it again: "))
        else:
            break
    generatePassword(length)

else:
    generatePassword()

