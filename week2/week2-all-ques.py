from functools import reduce

# Q1: Given a list let's see how to double each element of the given list. Using map()
a = [1, 2, 3, 4]
#Expected Output: [2, 4, 6, 8]

# Solution:
doubled = list(map(lambda x: x * 2, a))
print("Q1:", doubled)


# Q2: Use filter() and lambda to extract all even numbers from a list of integers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Expected Output: [2, 4, 6, 8, 10]

# Solution:
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Q2:", even_numbers)


# Q3: Use reduce() and lambda to find the longest word in a list of strings.
words = ["apple", "banana", "cherry", "date"]
#Expected Output: 'banana'

# Solution:
longest_word = reduce(lambda a, b: a if len(a) >= len(b) else b, words)
print("Q3:", longest_word)


# Q4: Use map() to square each number in the list and round the result to one decimal place.
my_floats = [4.35, 6.09, 3.25, 9.77, 2.16, 8.88, 4.59]
#Expected Output: [18.9, 37.1, 10.6, 95.5, 4.7, 78.9, 21.1]

# Solution:
squared_floats = list(map(lambda x: round(x ** 2, 1), my_floats))
print("Q4:", squared_floats)


# Q5: Use filter() to select names with 7 or fewer characters from the list.
my_names = ["olumide", "akinremi", "josiah", "temidayo", "omoseun"]
#Expected Output: ['olumide', 'josiah', 'omoseun']

# Solution:
short_names = list(filter(lambda name: len(name) <= 7, my_names))
print("Q5:", short_names)


# Q6: Use reduce() to calculate the sum of all numbers in a list. [1, 2, 3, 4, 5]
nums = [1, 2, 3, 4, 5]
#Expected Output: 15

# Solution:
total_sum = reduce(lambda a, b: a + b, nums)
print("Q6:", total_sum)