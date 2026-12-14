# 1. Basic sorting
nums = [5,2,9,1,5,6]
nums.sort()
print(f"Sorted numbers: {nums}")

nums.sort(reverse=True)
print(f"Reversed sorted: {nums}")

# 2. sorted() leaves original unchanged 
original = [3, 1, 4, 1, 5]
new_sorted = sorted(original)
print(f"Original: {original}")
print(f"New: {new_sorted}")

# 3. Sorting strings by length
words = ['banana', 'pie', 'washington', 'book']
words.sort(key=len)
print(f"Words by length: {words}")

# 4. Sorting a list of dictionaries (like contact book!)
contacts = [
    {'name': 'Shajid', 'phone':'1234567890'},
    {'name': 'Syam', 'phone': '9876545655'}, 
    {'name': 'Rahman', 'phone': '9191919191'}
]
contacts.sort(key=lambda contact: contact['name'])
print("\nContacts sorted by name: ")
for c in contacts:
    print(f" {c['name']} - {c['phone']}")
    