src = open("source.txt", "r")
dst = open("destination.txt", "w")
 
dst.write(src.read())
 
src.close()
dst.close()
 
print("File copied successfully")
