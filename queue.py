valid = True
queue = ["", "", "", "", ""]
MAXSIZE = 5

itemcount = 0
spaces = 0
userinput = False

def view():
    print(queue)

def enQueue(itemcount, MAXSIZE):
    if itemcount == MAXSIZE:
        print("No items can be added, the queue is full")
    else:
        insert = input("Enter the item you would like to append - ")
        queue[itemcount] = insert
        itemcount = itemcount + 1

    print("Queue:", queue)

    return itemcount

def deQueue(itemcount, MAXCOUNT):
    if (itemcount == 0):
        print ("List is empty")
    else:
        
        wantdelete = queue[0]
        queue[0] = ""
        print("Item", wantdelete, "has been deleted")

        for i in range(0, itemcount - 1, 1):
            queue[i] = queue[i + 1]

        queue[4 - i] = ""

        itemcount = itemcount - 1

        print("Queue:", queue)

        return itemcount

def IsFull(itemcount, MAXSIZE):
    if itemcount == MAXSIZE:
        print("Queue is full")
    else:
        spaces = MAXSIZE - itemcount
        print("Queue is not full, there are", spaces, "spaces left")

def IsEmpty(itemcount, MAXSIZE):
    if itemcount == 0:
        print("Queue is empty")
    else:
        print("Queue is not empty, there are", itemcount, "items")

while valid == True:
    print("Menu options:")
    print("1 - View queue")
    print("2 - Push onto queue")
    print("3 - Pop out of queue")
    print("4 - To check if the queue is full")
    print("5 - To check if the queue is empty")
    print("6 - Exit")

    while (userinput == False):
        choice = input("Please enter your menu choice - ")
        if (choice == "1"):
            userinput = True
        elif (choice == "2"):
            userinput = True
        elif (choice == "3"):
            userinput = True
        elif (choice == "4"):
            userinput = True
        elif (choice == "5"):
            userinput = True
        elif (choice == "6"):
            userinput = True
        else:
            print ("Error - try again")
            

    if choice == "1":
        view()
    elif choice == "2":
        itemcount = enQueue(itemcount, MAXSIZE)
    elif choice == "3":
        itemcount = deQueue(itemcount, MAXSIZE)
    elif choice == "4":
        IsFull(itemcount, MAXSIZE)
    elif choice == "5":
        IsEmpty(itemcount, MAXSIZE)
    elif choice == "6":
        print ("Exiting program")
        valid = False
    else:
        print("Incorrect input, try again")

    userinput = False
