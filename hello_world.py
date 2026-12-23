print('hello world')


def calculate_square_and_cube(number):
    square = number ** 2
    cube = number ** 3
    print(square)
    print(cube)

# Using the function for numbers 2, 3, and 4
calculate_square_and_cube(2)
calculate_square_and_cube(3)
calculate_square_and_cube(4)


def add_numbers(a, b):  # 'a' and 'b' are parameters
    return a + b

# Calling the function with arguments
result = add_numbers(5, 3)  # 5 and 3 are arguments
print("Sum:", result)