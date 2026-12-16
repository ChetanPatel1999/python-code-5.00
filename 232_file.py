#writelines:- write list which content string values
l1=["apple\n","mango\n","grapus\n","orange\n"]
file=open(r"c:\users\pc\desktop\ayushi\fruits.txt","w")
# for fruit in l1:
#     file.write(fruit)

file.writelines(l1)
file.close()