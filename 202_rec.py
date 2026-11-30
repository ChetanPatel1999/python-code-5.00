#wap to print 1 to 20 even numbers using recursion.
i=1    
def numbers():
    global i
    if i%2==0:
        print(i,end=" ")  # 2 4 6 8 10
    i=i+1 # 5
    if i <= 20:
       numbers()


#main program
numbers()