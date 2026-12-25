try:
    with open("week-2-python-practice/message.txt", "r") as file:

        content = file.read()

        uppercase_text = content.upper()

        print(uppercase_text)

except FileNotFoundError:
    print("File not found!")