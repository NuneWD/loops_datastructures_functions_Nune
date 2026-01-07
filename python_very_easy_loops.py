"""
Python Practice Sheet – Loops, Data Structures &
Functions
"""

"""
Instructions:
Solve all tasks using Python.
Write your own logic.
Use functions where required.
"""

"""
TASK 1 – Function Basics
Write a function greet_user(name) that prints a greeting
"""
def greet_user(name):
    print(f"Hello, {name}!")


"""
TASK 2 – Function Return
Write a function add_numbers(a, b) that returns the sum.
"""

def add_numbers(a, b):
    return a + b


"""
TASK 3 – While Loop Function
Create a function that prints numbers from 1 to n using a while loop
"""

def print_to_n(n):
    i = 1
    while i <= n:
        print(i)
        i += 1


"""
TASK 4 – For Loop Function
Write a function that prints all even numbers from 1 to 50.
"""
def print_evens():
    for i in range(2, 51, 2):
        print(i)


"""
TASK 5 – Condition Function
Create a function that checks if a person is adult or minor.
"""

def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"
    

"""
TASK 6 – List Processing
Write a function that returns the sum of numbers greater than 10.
"""

def sum_greater_than_10(numbers):
    total = 0
    for n in numbers:
        if n > 10:
            total += n
    return total


"""
TASK 7 – List Comprehension
Create a function that returns squares from 1 to n
"""

def get_squares(n):
    return [x**2 for x in range(1, n + 1)]


"""
TASK 8 – Nested Loop
Write a function that prints an n x n square of '*'.
"""

def print_square(n):
    for i in range(n):
        print('*' * n)

"""
TASK 9 – Matrix Function
Create a function that builds a 3x3 matrix filled with a given value.
"""

def build_matrix(value):
    matrix = []
    for i in range(3):
        row = [value] * 3
        matrix.append(row)
    return matrix

"""
TASK 10 – String Loop
Write a function that counts vowels in a string.
"""

def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

"""
TASK 11 – Dictionary Builder
Convert a list of words into a dictionary with word lengths.
"""

def word_lengths(words):
    return {word: len(word) for word in words}

"""
TASK 12 – Dictionary Filter
Return dictionary items with values > 50.
"""

def filter_dict(data):
    return {k: v for k, v in data.items() if v > 50}

"""
TASK 13 – Algorithm
Find the maximum value in a list without max().
"""

def find_max(numbers):
    if not numbers:
        return None
    highest = numbers[0]
    for n in numbers:
        if n > highest:
            highest = n
    return highest


"""
TASK 14 – User Input Loop
Ask numbers until 0, then return total.
"""

def get_total_input():
    total = 0
    while True:
        num = int(input("Enter number (0 to stop): "))
        if num == 0:
            break
        total += num
    return total


"""
TASK 15 – Mixed Challenge
Return min, max, and average of a list
"""

def list_stats(numbers):
    if not numbers:
        return None
    return {
        "min": min(numbers),
        "max": max(numbers),
        "average": sum(numbers) / len(numbers)
    }


"""
TASK 16 – Nested Lists
Print values from list of lists.
"""

def print_nested_list(matrix):
    # The outer loop goes through each row
    for row in matrix:
        # The inner loop goes through each item in that row
        for item in row:
            print(item)

# Example usage:
my_list = [[1, 2], [3, 4], [5, 6]]
print_nested_list(my_list)


"""
TASK 17 – List Filter
Return only odd numbers from a list.
"""

def get_odd_numbers(numbers):
    odds = []
    for n in numbers:
        if n % 2 != 0: 
            odds.append(n)
    return odds


"""
TASK 18 – Pattern
Print a triangle pattern using '*'
"""

def print_triangle(rows):
    for i in range(1, rows + 1):
        print('*' * i)

"""
TASK 19 – Dictionary Loop
Print key -> value for dictionary.
"""

def print_dictionary_items(data):
    # We use .items() to get both the key and value at the same time
    for key, value in data.items():
        print(f"{key} -> {value}")

# Example usage:
my_inventory = {"milk": 10, "bread": 5, "eggs": 12}
print_dictionary_items(my_inventory)


"""
TASK 20 – Mini Project
Use 3 functions to manage student scores
"""

# 1. Function to add a score
def add_score(scores, name, score):
    scores[name] = score

# 2. Function to calculate average
def average_score(scores):
    return sum(scores.values()) / len(scores)

# 3. Function to find top student
def top_student(scores):
    return max(scores, key=scores.get)