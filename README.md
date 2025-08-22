# Password Generator

A simple Python password generator that creates secure passwords with customizable length. 
It ensures at least one uppercase letter, one lowercase letter, one digit, and one special character. 
Users can also save the generated password with a timestamp in a file.

## Features
- Generate strong passwords with uppercase, lowercase, digits, and symbols
- Customizable password length
- Save passwords to a file with current date & time
- Optional default file name (`password.txt`)
- User-friendly prompts and input validation

## How to Use
1. Clone the repository:

```
   git clone https://github.com/shraddhashirooru/password-generator.git
```

2. Navigate to the project folder:

```
cd password-generator
```

3. Run the Python script:
   
```
python password_generator.py
```
## Example Output:

```
Do you want to choose specific length of the password? (Y/N): y
Enter the length: 6
✅ Password created successfully.
 🗃️ Do you want to save the password in a file? (Y/N): y
Enter file name: (e.g. password.txt) text1.txt
✅Password saved successfully in text1.txt file 
Thank you for using the password generator!

Process finished with exit code 0
```
Open text1.txt file to see the saved password

```
Date & Time: Friday, August 22, 2025 12:57 PM
Password: Uf+62[
```

## Dependencies
- Python 3.x
- Standard libraries: random, string, os, datetime
