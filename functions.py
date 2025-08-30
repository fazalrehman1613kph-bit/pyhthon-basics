# loops.py

print(">>> For Loop with range():")
# This will run 5 times. The variable 'i' will be 0, then 1, then 2, etc.
for i in range(5):
    print("Iteration number:", i)

print("\n") # Print two newlines
print(">>> For Loop with a list:")
fruits = ["apple", "mango", "banana", "orange"]
for fruit in fruits:
    print("I like", fruit)

print("\n")
print(">>> While Loop:")
count = 0
# This will run as long as 'count' is less than 3
while count < 3:
    print("Count is:", count)
    count = count + 1 # This is crucial! Without it, the loop runs forever.

print("Loop finished!")