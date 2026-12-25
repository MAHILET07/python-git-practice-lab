sales = []

with open("week-2-python-practice/sales.txt", "r") as file:
    for line in file:
        try:
            number = int(line.strip())
            sales.append(number)

        except ValueError:
            continue

total = sum(sales)

print("Sales:", sales)
print("Total sales:", total)