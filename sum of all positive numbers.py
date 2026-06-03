Varnum = int(input("Enter a number: "))

if Varnum < 0:
    print("Enter a positive Number")
else:
    Varsum = 0
    while(Varnum > 0):
        Varsum += Varnum
        Varnum -= 1
    
    
    print("The Sum is : ", Varsum)

