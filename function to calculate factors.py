def fact_user(Varnum):
    print("The Factors of ", Varnum, "are:")
    for j in range(1, Varnum + 1):
        if Varnum % j == 0:
            print(j)

Varnm = int(input("Enter a number to see the factors: "))

fact_user(Varnm)