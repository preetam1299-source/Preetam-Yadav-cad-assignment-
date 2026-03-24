# Queue implementation using list

queue = []

# Enqueue (add element)
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue after enqueue:", queue)

# Dequeue (remove element)
queue.pop(0)

print("Queue after dequeue:", queue)

# Front element
print("Front element:", queue[0])

# Check empty
if len(queue) == 0:
    print("Queue is empty")
else:
    print("Queue is not empty")