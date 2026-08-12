# QUESTION 1

roll_number = 12345678

digits = [int(digit) for digit in str(roll_number)]
L = [digit * 10 for digit in digits]

print("Original L:", L)

L.append(150)
print("After append:", L)

L.insert(2, 250)
print("After insert:", L)

L.remove(150)
print("After remove:", L)

L.pop(2)
print("After pop:", L)

L.sort()
print("Ascending:", L)

L.sort(reverse=True)
print("Descending:", L)

print("First three:", L[:3])
print("Last three:", L[-3:])

average = sum(L) / len(L)
above_average = [x for x in L if x > average]

print("Average:", average)
print("Greater than average:", above_average)


# QUESTION 2

original_L = [digit * 10 for digit in digits]
scores = tuple(original_L[:8])

print("\nScores:", scores)

highest_score = max(scores)
highest_index = scores.index(highest_score)

lowest_score = min(scores)
lowest_count = scores.count(lowest_score)

print("Highest score:", highest_score)
print("Highest score index:", highest_index)
print("Lowest score:", lowest_score)
print("Lowest score count:", lowest_count)

reversed_scores = list(reversed(scores))
print("Reversed tuple as list:", reversed_scores)

user_score = int(input("Enter a score: "))

if user_score in scores:
    print("First occurrence index:", scores.index(user_score))
else:
    print("Score is not present in the tuple.")

try:
    scores[0] = 100
except TypeError as e:
    print("Error:", e)

first_score, second_score, *remaining_scores = scores

print("First score:", first_score)
print("Second score:", second_score)
print("Remaining scores:", remaining_scores)


# QUESTION 3

import random

random.seed(roll_number)

numbers = [random.randint(100, 900) for _ in range(100)]

print("\nRandom numbers:")
print(numbers)

odd_numbers = [num for num in numbers if num % 2 != 0]

print("Odd numbers:")
print(odd_numbers)
print("Number of odd numbers:", len(odd_numbers))

even_numbers = [num for num in numbers if num % 2 == 0]

print("Even numbers:")
print(even_numbers)
print("Number of even numbers:", len(even_numbers))


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


prime_numbers = [num for num in numbers if is_prime(num)]

print("Prime numbers:")
print(prime_numbers)
print("Number of prime numbers:", len(prime_numbers))


frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

most_frequent_number = max(frequency, key=frequency.get)
most_frequent_count = frequency[most_frequent_number]

print("Most frequent number:", most_frequent_number)
print("Number of occurrences:", most_frequent_count)


# QUESTION 4

A = {digit * 7 for digit in digits}
B = {digit * 9 for digit in digits}

print("\nSet A:", A)
print("Set B:", B)

union = A.union(B)
print("Union:", union)

intersection = A.intersection(B)
print("Intersection:", intersection)

A_minus_B = A.difference(B)
B_minus_A = B.difference(A)

print("A - B:", A_minus_B)
print("B - A:", B_minus_A)

symmetric_difference = A.symmetric_difference(B)
print("Symmetric Difference:", symmetric_difference)

print("A is subset of B:", A.issubset(B))
print("B is superset of A:", B.issuperset(A))

X = int(input("Enter a value to remove from A: "))

A.discard(X)

print("A after discard:", A)


# QUESTION 5

my_dict = {
    "name": "Raghav Sharma",
    "roll_no": "12345678",
    "branch": "COPC",
    "age": 20,
    "city": "Delhi"
}

print("\nOriginal Dictionary:")
print(my_dict)

my_dict["location"] = my_dict.pop("city")
my_dict["cgpa"] = 8.56

print("After changing city to location and adding CGPA:")
print(my_dict)

my_dict["age"] += 1

print("After increasing age:")
print(my_dict)

dict_pop = my_dict.copy()
removed_branch = dict_pop.pop("branch")

print("Using pop():")
print(dict_pop)
print("Removed value:", removed_branch)

dict_del = my_dict.copy()
del dict_del["branch"]

print("Using del:")
print(dict_del)

print("Key-value pairs:")

for key, value in my_dict.items():
    print(f"{key} → {value}")

if "email" in my_dict:
    print("Email:", my_dict["email"])
else:
    print("Email is not available.")

friend_dict = {
    "name": "Aman Verma",
    "roll_no": "87654321",
    "branch": "CSE",
    "age": 21,
    "city": "Mumbai"
}

merged_dict = {**my_dict, **friend_dict}

print("Friend Dictionary:")
print(friend_dict)

print("Merged Dictionary:")
print(merged_dict)

string_values = {
    key: value
    for key, value in my_dict.items()
    if isinstance(value, str)
}

print("String values dictionary:")
print(string_values)