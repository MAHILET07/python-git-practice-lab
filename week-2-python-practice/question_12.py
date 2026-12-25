numbers = []

with open("week-2-python-practice/numbers.txt", "r") as file:

    for line in file:
        try:
            number = int(line.strip())
            numbers.append(number)

        except ValueError:
            continue

total = sum(numbers)

print("Numbers:", numbers)
print("Sum:", total)