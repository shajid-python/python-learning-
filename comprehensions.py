# The old way (using a for loop)
nums = [1, 2, 3, 4, 5, 6,]
evens = []
for num in nums:
    if num % 2 == 0:
        evens.append(num)
print(evens)

# The NEW way (list comprehension) - one line!
evens_new = [num for num in nums if num % 2 == 0]
print(evens_new)