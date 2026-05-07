#error handling
#1.syntax errors--->compile error
#2.run time errors--->during execution time
#3.logical error--->error in logic(it cant visible)

#syntax error
'''for i in range(10):
    print(i'''
#run time error
'''a=int(input())
b=int(input())
print(a//b)'''

#logical error
'''a=12
b=23
print(a-b)
'''

#file handling
#dont use print function
#File handling means working with files to:

#Store data permanently 📁
#Read data later
#Update or delete contentFile handling means working with files to:

#Store data permanently 📁
#Read data later
#Update or delete content

#Modes:
#"r" → Read
#"w" → Write (overwrites file)
#"a" → Append
#"x" → Create new file


#write()
'''a=open("navya.txt","w")
a.write("codegnan")
a.close()'''

'''a=open("navya.txt","w")
a.write("hello world")
a.close()'''

'''a=open("navya.txt","w")
b=input("enter the data")
a.write(b)
a.close()'''

#readlines()
#a=open("navya.txt")
#print(a.read())
#print(a.readline())
#print(a.readlines())
#print(a.read(9))

#writelines()#it makes every object side by side
'''a=open("class.txt","w")
b=["ashika","navya","prasanna","priya"]
a.writelines("\n".join(b))
a.close()'''

#join() is a string method used to combine elements of a list (or any iterable) into a single string.
# "separator".join(iterable)

# separator → what you want between elements (space, comma, newline, etc.)
# iterable → list/tuple of strings

'''a=open("calendar.py")
print(a.read())
'''
'''a=open("C:\\Users\\bagad\\Downloads\\batch031\\break_
       continue_pass.py")
print(a.read())'''


#exceptional handling:to handle errors (exceptions) so that your program doesn’t crash suddenly and can continue running smoothly.
       #try:instructions from which we are expecting the exceptions
       #except:exceptions is raised in try block it will be handle by this block
       #else:optional(no_exceptions)
       #finally:always executes
while True:
    a=int(input("a value"))
    b=int(input("b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends......")
       
