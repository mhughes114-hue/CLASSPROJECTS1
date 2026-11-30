user_input = int(input("Give me a number: "))

while user_input > 0:
    print("OK")
    user_input -= 1

for i in range(4, 20, 3): # range(end), range(start, end), range(start, end, stepsize)
    print("OKTWO", i)