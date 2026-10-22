import sys

def solution(head):
    # Иду по списку от головы, пока не дойду до конца
    current = head
    while current is not None:
        sys.stdout.write(str(current.value) + '\n')
        current = current.next