import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}" # brackets ok
expression2 = "[(2+3]/4)"                 # brackets not correct
expression3 = "(2-3*4+(5/6)"              # brackets not correct


def brackets_ok(expression):
    stack = queue.LifoQueue()
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in '([{':
            stack.put(char)
        elif char in ')]}':
            if stack.empty():
                return False
            if stack.get() != pairs[char]:
                return False

    return stack.empty()


for expr in [expression1, expression2, expression3]:
    if brackets_ok(expr):
        print(f"{expr}  -->  brackets OK")
    else:
        print(f"{expr}  -->  brackets NOT correct")