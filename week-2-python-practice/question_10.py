def is_palindrome(x):

    if x < 0:
        return False

    number = str(x)

    reversed_number = number[::-1]

    return number == reversed_number


print(is_palindrome(121))
print(is_palindrome(-121))
print(is_palindrome(123))