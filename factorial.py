def factorial(n):
    if n == 1:
        return n
    else:
        return n * factorial(n-1)

def counter_helper(target):
    counter = counter_recursion(0, target)
    return counter

def counter_recursion(count, target):
    if target == count:
        return count
    else:
        return counter_recursion(count + 1, target)

if __name__ == "__main__":
   #  f = factorial(7)
   # print(f)
   c = counter_helper(5)
   print(c)