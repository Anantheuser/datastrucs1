lst = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]

print("the list: ", lst)
print("length of the list: ", len(lst))
print("first element: ", lst[0])
print("Last element: ", lst[-1])

lst.append("papaya")
print("after adding a fruit: ", lst)

lst.pop(7)
print("after removing the added fruit: ", lst)

lst.remove("cherry")
print("after removing an element by value: ", lst)

lst.reverse()
print("after reversing the list: ", lst)

lst.sort()
print("after sorting the list in alphabetical order: ", lst)

print("multiply the list: ", lst*2)

lst = lst[2:4]
print("after slicing the list: ", lst)

lst.clear()
print(" an empty list: ", lst)