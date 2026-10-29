import sys

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self.head = None  
        self.tail = None  
        self.size = 0     

    def put(self, x):
       
        new_node = Node(x)
        if self.tail is None:

            self.head = new_node
            self.tail = new_node
        else:
            
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def get(self):

        if self.head is None:
            return "error"
        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None
        self.size -= 1
        return value

    def get_size(self):
        
        return self.size


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    queue = Queue()
    idx = 1
    out = []
    
    for _ in range(n):
        cmd = input_data[idx]
        if cmd == "put":
            x = input_data[idx + 1]
            queue.put(x)
            idx += 2
        elif cmd == "get":
            out.append(queue.get())
            idx += 1
        elif cmd == "size":
            out.append(str(queue.get_size()))
            idx += 1
    
    print("\n".join(out))


if __name__ == '__main__':
    solve()