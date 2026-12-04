def username_validator(username):

    if len(username) < 5:
        return "Username must contain at least 5 characters."

    elif len(username) > 15:
        return "Username must not exceed 15 charcters."

    elif not username[0].isalpha():
        return "Username must start with letter."

    elif not username.replace("_","").isalnum():
        return "Only letter, numbers and underscore allowed"

    else:
        return "Valid username!"


username = input("Enter username: ")

result = username_validator(username)

print(result)