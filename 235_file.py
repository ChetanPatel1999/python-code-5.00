#copy image one folder another folder
file = open(r"C:\Users\PC\Desktop\rimzim\cat.jpg","rb")
data=file.read()
file.close()



file = open(r"C:\Users\PC\Desktop\ayushi\kittin.jpg","wb")
file.write(data)
file.close()
print("image copy succefully")