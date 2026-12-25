def move_zeroes(nums):

    non_zero = []

    for num in nums:
        if num != 0:
            non_zero.append(num)

    zero_count = len(nums) - len(non_zero)

    for i in range(zero_count):
        non_zero.append(0)

    nums[:] = non_zero


numbers = [0, 1, 0, 3, 12]

move_zeroes(numbers)

print(numbers)