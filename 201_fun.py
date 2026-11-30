#wap to print 1 to 10 numbers using recursion
i=1    
def numbers():
    global i
    print(i,end=" ")  # 1 2 3 4  5
    i=i+1 # 6
    if i <= 10:
       numbers()


#main program
numbers()