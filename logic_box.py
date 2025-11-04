print("welcome to the Pattern Generator and Nunber Analyzer!")
print("")
print("")
print('select an opetion-:')
print("1.Right-angled Tringle")
print("2.Pyramid")
print("3.Lift-angled Tringle")
print("4.Analyze a range of number")
choice=int(input("Enter your choice-:"))
pattern=int(input("Enter  the number of rows for the pattern"))

choice==1
print("Right-angled Tringle")
for i in range (1,6):
    print("",end=i)
    for j in range(1,6+j):
        print("*",end="")
        print("")
       


choice==2
print("Pyramid")
for  i in range(1,6):
    for j in range(i,6):
        print(" ",end=" ")
    for k in range(0,i):
        print("*", end=" ")
    for m in range(i,1,-1):
        print("*",end=" ")
    print(" ")

choice==3
print("Lift-angled Tringle")
for i in range (1,6):
    for j in range(1,6-i):
        print(" ",end="")
    for k in range(1,6+k):
        print("*",end="")
    print("")

    
