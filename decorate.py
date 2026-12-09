import time
from functools import wraps

def timing(func):
    @wraps(func)
    def wrapping(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        end = time.time()
        print(f"that function took {end-start} milliseconds")
        return res
    return wrapping

def logging(func):
    @wraps(func)
    def wrapping(*args, **kwargs):
        with open("software.log", "a") as log:
            log.write(f"the function got ran at {time.time()}")
        res = func(*args, **kwargs)
        return res
    return wrapping

@logging
def longFunction(x):
    factorial = 1
    f = 1
    while factorial <= x:
        f = (factorial + 1)
        factorial += 1
    time.sleep(0.1)
    return f

if __name__ == "__main__":
    print(longFunction(12))