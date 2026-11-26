fruits = ["apple", "mango", "banana"]
fruits.append("kiwi")            # O(1): add at the end
print(fruits)
fruits.remove("mango")           # O(n): finds the first "mango", then closes the gap
print(fruits)
last = fruits.pop()              # O(1): take the last item out
print(last, fruits)
fruits.sort()                    # O(n log n): A to Z, changes this list
print(fruits)
fruits.reverse()                 # O(n): flips the order of this list
print(fruits)
if "cherry" in fruits:           # check first, so a missing item cannot crash
    fruits.remove("cherry")
print("cherry" in fruits)
