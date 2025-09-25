#Write  Data to a file
#Write()--> writes a string to a file
f = open("file1.txt", "w")  #open file in write mode
f.write("Hello World\n")    #write string to file
f.close()                   #close the file

#Writelines()--> writes a list of strings to a file
f = open("file2.txt", "w")  #open file in write mode
f.writelines(["Line 1\n", "Line 2\n", "Line 3\n"])          #write list of strings to file
f.close()                   #close the file

#Reading Data from a file
#read()--> reads the entire file as a single string
f = open("file1.txt", "r")  #open file in read mode
print(f.read())            #read entire file
print(f.read(5))         #read first 5 characters
f.close()                  #close the file

#readline()--> reads a single line from the file
f = open("file2.txt", "r")  #open file in read mode
print(f.readline())         #read first line
print(f.readline())         #read second line
print(f.readline())         #read third line
f.close()                   #close the file

#readlines()--> reads all lines and returns a list of strings
f = open("file2.txt", "r")  #open file in read mode
lines = f.readlines()       #read all lines into a list
print(lines)                 #print the list of lines
f.close()                   #close the file

#Random Access File Operations
#tell()--> returns the current  pointer position
#seek(offset,from_where)--> moves file pointer to a specific location
#Example:
f = open("file2.txt", "r")  #open file in read mode
print(f.read(5))            #read first 5 characters
print("Pointer position :", f.tell())  #get current pointer position
f.seek(0)                   #move pointer to the beginning of the file
