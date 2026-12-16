# #read from file
# file= open(r"c:\users\pc\desktop\ayushi\sqaure.txt","r")
# data=file.read()
# print(data)
# file.close()


# #read from file
# file= open(r"c:\users\pc\desktop\ayushi\sqaure.txt","r")
# data=file.read(10)
# print(data)
# file.close()


# #read from file
# file= open(r"c:\users\pc\desktop\ayushi\sqaure.txt","r")
# data=file.readline()
# print(data)
# data=file.readline()
# print(data)
# file.close()


#read from file
file= open(r"c:\users\pc\desktop\ayushi\sqaure.txt","r")
data=file.readlines()
print(data)
# for line in data:
#     print(line)

for i in range(2,4):
    print(data[i])
file.close()
