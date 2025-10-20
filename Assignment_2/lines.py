import sys

if not sys.argv[1].endswith(".py"):     # to verify if it's a python file
        raise NotPythonFile             #if not raise an error

if len(sys.argv)!=2 and len(sys.argv)!=0:   # to verify if there is only one argument
    raise Error                             # if not raise an error


compt=0                  # compt is an integer
try:
    file=open(sys.argv[1],"r")       #to open the file
    for ligne in file:          #check all the lines of the file
        ligne=ligne.strip()     #remove all space
        if ligne=="" or ligne.startswith("#"):      #to verify if the line is not empty or start with '#'
            continue
        compt+=1
    print(compt)
    file.close()        #close the lecture of the file

except FileNotFoundError:
    sys.exit()
except IndexError:
    sys.exit()
except NotPythonFile:
    sys.exit()
except Error:
    sys.exit()


## an other option is
## with open(sys.argv[1],"r") as file:
##        for ligne in file:
##This close automaticly the file
