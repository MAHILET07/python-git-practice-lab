def my_sqrt(x):

    i = 0

    while (i + 1) * (i + 1) <= x:
        i += 1

    return i


print(my_sqrt(4))
print(my_sqrt(8))
print(my_sqrt(16))