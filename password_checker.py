import getpass #to hide password on screen
import string

password = getpass.getpass("Enter your password:")

has_upper = False
has_lower = False
has_digit = False
has_special = False

for char in password:

    if char.isupper():
        has_upper = True 

    elif char.islower():
        has_lower = True

    elif char.isdigit():
        has_digit = True

    elif char in string.punctuation:
        has_special = True

score = 0

if len(password) >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special :
    score += 1

print("\n----- Password security report ---------")

if score <= 2:
    print("Password Strength: WEAK")

elif score <= 4:
    print("Password Strength: MEDIUM")

else:
    print("Password Strength: STRONG")


print("\nSuggestions:")

if len(password) < 8:
    print("Use at least 8 characters.")

if not has_upper:
    print("Add a uppercase letter.")

if not has_lower:
    print("Add a lowecase letter.")

if not has_digit:
    print("Add a number.")

if not has_special:
    print("Add a special character.")

if score == 5:
    print("All basic securty requirements satisfied!")
