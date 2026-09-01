import random

# Q1
roll_no = input("Enter your 10-digit roll number: ")
digits = [int(d) for d in roll_no]

L = [d * 10 for d in digits]

# Q1(i)
print(L)

# Q1(ii)
L.append(100)
print(L)

L.insert(2, 200)
print(L)

# Q1(iii)
L.remove(100)
print(L)

L.pop(2)
print(L)

# Q1(iv)
L.sort()
print(L)

L.sort(reverse=True)
print(L)

# Q1(v)
print(L[:3])
print(L[-3:])

# Q1(vi)
average = sum(L) / len(L)
new_list = [x for x in L if x > average]
print(new_list)


# Q2
scores = tuple(L[:8])

# Q2(i)
highest = max(scores)
lowest = min(scores)

print(highest)
print(scores.index(highest))
print(lowest)
print(scores.count(lowest))

# Q2(ii)
# Tuples are immutable, so they cannot be reversed in place.
reversed_scores = list(reversed(scores))
print(reversed_scores)

# Q2(iii)
score = int(input("Enter a score: "))

if score in scores:
    print(scores.index(score))
else:
    print("Score not present")

# Q2(iv)
scores[0] = 100

# Q2(v)
first, second, *remaining = scores
print(first)
print(second)
print(remaining)


# Q3
random.seed(int(roll_no))

numbers = [random.randint(100, 900) for _ in range(100)]

# Q3(i)
print(numbers)

# Q3(ii)
odd_numbers = [x for x in numbers if x % 2 != 0]
print(odd_numbers)
print(len(odd_numbers))

# Q3(iii)
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)
print(len(even_numbers))

# Q3(iv)
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

prime_numbers = [x for x in numbers if is_prime(x)]
print(prime_numbers)
print(len(prime_numbers))

# Q3(v)
most_frequent = max(set(numbers), key=numbers.count)
print(most_frequent)
print(numbers.count(most_frequent))


# Q4
A = {digit * 7 for digit in digits[:8]}
B = {digit * 9 for digit in digits[:8]}

print(A)
print(B)

# Q4(vi)
print(A.union(B))

# Q4(vii)
print(A.intersection(B))

# Q4(viii)
print(A.difference(B))
print(B.difference(A))

# difference() returns elements present in one set but not the other, while symmetric_difference() returns elements present in either set but not both.

# Q4(ix)
print(A.symmetric_difference(B))

# Q4(x)
print(A.issubset(B))
print(B.issuperset(A))

# Q4(xi)
X = int(input("Enter a value: "))
A.discard(X)
print(A)

# discard() does not raise an error if the value is not present, unlike remove().


# Q5
my_dict = {
    "name": "Raghav Sharma",
    "roll_no": roll_no,
    "branch": "CSE",
    "age": 20,
    "city": "Patiala"
}

# Q5(i)
my_dict["location"] = my_dict.pop("city")
print(my_dict)

# Q5(ii)
my_dict["cgpa"] = 8.5
print(my_dict)

# Q5(iii)
my_dict["age"] += 1
print(my_dict)

# Q5(iv)
dict_pop = my_dict.copy()
dict_del = my_dict.copy()

dict_pop.pop("branch")
print(dict_pop)

del dict_del["branch"]
print(dict_del)

# pop() removes and returns the value, while del removes the key-value pair without returning it.

# Q5(v)
for key, value in my_dict.items():
    print(key, "→", value)

# Q5(vi)
if "email" in my_dict:
    print(my_dict["email"])
else:
    print("Email key not found")

# Q5(vii)
friend_dict = {
    "name": "Aman",
    "roll_no": "2401234567",
    "branch": "CSE",
    "age": 20,
    "city": "Chandigarh"
}

merged_dict = {**my_dict, **friend_dict}
print(merged_dict)

# When both dictionaries have the same key, the value from the second dictionary wins.

# Q5(viii)
string_dict = {
    key: value
    for key, value in my_dict.items()
    if isinstance(value, str)
}

print(string_dict)