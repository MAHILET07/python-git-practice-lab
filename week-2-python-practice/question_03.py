# Write user activity to the file
with open("log.txt", "a") as file:
    file.write("User logged in\n")

# Read the full log history
with open("log.txt", "r") as file:
    history = file.read()

print(history)