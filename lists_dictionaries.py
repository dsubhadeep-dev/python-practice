# --------------------list--------------------
fruits = ["mango", "apple", "banana"]
print("Original list: ", fruits)

fruits.append("orange")
fruits.insert(1, "grapes")
print("List after adding: ", fruits)

fruits[0] = "pineapple"
print("List after updating: ", fruits)

fruits.remove("banana")
print("List after removing banana: ", fruits)
last_fruit = fruits.pop()
print("Removed: ", last_fruit)
print("After popping ", last_fruit, ": ", fruits)


# ---list methods---
numbers = [40, 10, 30, 20, 10]
print("Numbers: ", numbers)
print("index of 30: ", numbers.index(30) + 1)
print("count of 10: ", numbers.count(10))

numbers.sort()
print("Numbers after sorting: ", numbers)

numbers.reverse()
print("Numbers after reversing: ", numbers)

print("itering through fruits: ")
for fruit in fruits:
    print(fruit)


# --------------------dictionaries--------------------
student = {
    'name' : 'Rahul',
    'roll' : 101,
    'marks' : 90
}
print('\nOriginal dictionary: ', student)

student['course'] = 'CSE'
student['marks'] = 90
print('student after adding and updating: ', student)

print('student name: ', student['name'])
print('marks: ', student['marks'])

student.pop('roll')
print('after removing roll: ', student)

#----------dictionary methods-----------
print('keys:', list(student.keys()))
print('values: ', list(student.values()))
print('items: ', list(student.items()))

print('\nStudent details:')
for key, value in student.items():
    print(key,' : ',value)