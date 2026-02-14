n = int(input())
for i in range(1,n+1):
    if (i == 1):
        row =""
        row += (n-i)*(" ")+str(n-i)
        print(row)
    elif (i == n):
        for j in range(n):
            row =""
            print((n-1+j),end =" ")
        print()
    else:
        row =""
        left_spaces = n-i
        middle_space = (2*(i)-4)
        row += left_spaces*" "+str(n-1)+" "+middle_space*" "+str(i+3)
        print(row)

