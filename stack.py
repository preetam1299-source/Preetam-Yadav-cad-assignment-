# Stack implementation using list

stack = []

# Push (add element)
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack after push:", stack)

# Pop (remove element)
stack.pop()

print("Stack after pop:", stack)

# Peek (top element)
print("Top element:", stack[-1])

# Check empty
if len(stack) == 0:
    print("Stack is empty")
else:
    print("Stack is not empty")