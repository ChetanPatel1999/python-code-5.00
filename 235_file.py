#copy image one folder another folder
try:
  file = open(r"C:\Users\PC\Desktop\rimzim\cat.jpg","rb")
except FileNotFoundError as e:
  print(e)  
else:
   data=file.read()
finally:
    file.close()



file = open(r"C:\Users\PC\Desktop\ayushi\kittin.jpg","wb")
file.write(data)
file.close()
print("image copy succefully")