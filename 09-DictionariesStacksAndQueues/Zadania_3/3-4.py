import queue

def converter(number):
    binary_number = queue.LifoQueue()

    remainder = 0
    while number > 0:
        remainder = number % 2
        binary_number.put(remainder)
        number = number // 2
        
    binary = ""
    while not binary_number.empty():
        binary += str(binary_number.get())

    return binary

n = 18

print(f"Natural number: {n}")
print(f"Binary number: {converter(n)}")