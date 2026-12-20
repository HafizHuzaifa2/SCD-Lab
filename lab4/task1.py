
def process_list(func, data):
    return list(map(func, data))
def square(x):
    return x * x
def cube(x):
    return x * x * x
def double(x):
    return x * 2
def triple(x):
    return x * 3
def increment(x):
    return x + 1
def decrement(x):
    return x - 1
def half(x):
    return x / 2
def mode(x):
    return x%2

numbers = [1, 2, 3, 4, 5]

print("Original List:", numbers)
print("Squares:", process_list(square, numbers))
print("Cubes:", process_list(cube, numbers))
print("Doubles:", process_list(double, numbers))
print("Triples:", process_list(triple, numbers))
print("Increment:", process_list(increment, numbers))
print("Decrement:", process_list(decrement, numbers))
print("Half:", process_list(half, numbers))
print("Negative:", process_list(mode, numbers))
