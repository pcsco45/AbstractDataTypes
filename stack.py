MAXSIZE = 5
stack = []
cache = ""

def push(pstack, pitem):
    stack.insert(0, pitem)

def IsFull(pstack, MAXSIZE):
    length = len(pstack)
    if (length == MAXSIZE):
        print("Stack is full")
        return "FULL"
    else:
        print("List is not full")
        return "NOT FULL"

def IsEmpty(pstack):
    length = len(pstack)
    if (length == 0):
        print("Stack is empty")
        return "EMPTY"
    else:
        print("Stack is not empty")
        return "NOT EMPTY"

def peek(pstack, psize):
    ReturnItem = pstack[0]
    return ReturnItem

def CheckSize(pstack):
    length = len(pstack)
    print("Length of stack is ", length)
    return length

def pop(pstack, psize):
    if psize == 0:
        print("No items in stack")
    else:
        ReturnItem = pstack[0]
        return ReturnItem

    


FullCheck = IsFull(stack, MAXSIZE)
if FullCheck == "FULL":
    print("Cannot append item, stack is full")
else:
    cache = input("What item do you want to add?")
    push(stack, cache)
    print(cache, "has been added")

print(stack)

length = CheckSize(stack)
print(peek(stack, length))

CheckSize(stack)
IsFull(stack, MAXSIZE)
IsEmpty(stack)

length = CheckSize(stack)
checkk = pop(stack, length)
del stack[0]
print(checkk)
print(stack)
