varmin = int(input("Enter the start range:"))
varmax = int(input("Enter the end range:"))

print("Prime numbers in between", varmin, "and", varmax, "are:")

for varj in range(varmin, varmax+1):
    if varj > 1:
        is_Prime = True  #  ADD THIS LINE HERE (indented under if varj > 1)
        
        for j in range(2, varj):
            if(varj % j)==0:
                is_Prime = False
                break
                
        if is_Prime:     # This needs to be lined up with the inner 'for' loop
            print(varj)