import queue

"""
A stack is a linear data structure that follows
the Last In, First Out (LIFO) principle.
This means the last element added to the stack
is the first one to be removed. Think of a stack
as a pile of plates — the last plate you place
on the top is the first one you'll take off.
"""

# creates a stack
cards = queue.LifoQueue()

# adds elements to the top of the stack
#cards.put('King of Hearts \u2665')    
#cards.put('Queen of Diamonds \u2666')  
#cards.put('Jack of Spades \u2660')
for number in [2, 3, 7, 4, 1, 9, 8]:
    cards.put(number)

last = cards.get()
second = cards.get()
print(f"Sum of the last two elements: {last + second}")

remaining_sum = 0
while not cards.empty():
    remaining_sum += cards.get()

print(f"Sum of the reamining numbers: {remaining_sum}")

"""
Note the order of the printed elements.
The last added element is printed first.
"""
