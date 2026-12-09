# Define the greater_than function
def greater_than(x, y):
    if x > y:
        return True
    else:
        return False

# --- Scenario 1: a = 2, b = 3 ---
a = 2
b = 3
result = greater_than(a, b)
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))

# --- Scenario 2: a = 10, b = 6 ---
a = 10
b = 6
result = greater_than(a, b)
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))
