#wap to print table of given number using recursion.
i=1    
def table(num):
    global i
    print(num*i)
    i=i+1 #3
    if i <= 10:
       table(num)


#main program
table(8)