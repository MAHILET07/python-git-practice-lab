def invert_dictionary(original):

    inverted = {}

    for key, value in original.items():

        inverted.setdefault(value, []).append(key)

    return inverted


students = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

result = invert_dictionary(students)

print(result)