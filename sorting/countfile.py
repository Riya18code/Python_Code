f= open("students.txt","r")

lines= f.readlines()

count= len(lines)
print("total lines:",count)
f.close()