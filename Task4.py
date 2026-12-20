
x = 100

def display():
    # Local variable
    y = 50

    print("Local variable:", y)
    print("Global variable:", x)


display()

print("Outside function - Global variable:", x)