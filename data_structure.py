#Variable is used it store a value
#Data structure - organise the code and structures it
#list
#tuple
# #[] = list
#() = Tuple
#{} = Set or Dictionary
colors = ("red","blue","purple")
sam,enoch,lily = colors #unpacking

print(lily)
#Dictionaries
#stores content in pairs
d = {
    "sam":"red"
    "enoch":"blue"
}
print(d)


# Set
myset = {}
print(type(myset))

myset = {1, 2, 3, 4, 5, 6}
print(type(myset))

myset = {1, 2, 3, 3, 3, 4, 5, 6}  # no duplicates allowed
print(myset)

myset.add(12)  # add new item
print(myset)

myset.remove(1)  # remove
print(myset)
