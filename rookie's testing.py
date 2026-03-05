# statement
print("hello,world")

#python system
import sys
print(sys.version)

# print using single quotes
print('viraj')

#print new line but code one line
import sys
print(sys.version) ; print('viraj') 

#prin one line but code 2 lines (spece of output depend on between qouets spaces )
print("viraj", end=" ")
print("i will print on the same line.")

#print one line also code one line 
print("x" , 3 , "y")

#function(commenly used four speces but only one speace enough)
if 5 > 2:
    print("five is greater than two")
ython
#variables
x = 5
y = 'javis'
#if you have to execute one by one,begining of the commands must be lefe align 
print(x)
print(y)

#errors
#print("x")
 #print(y)

#unnessesary qouets to print numbers
print(2, end="        ")
print(2,3,4)
print(3+4)
print(2*5)
#mix text and numbers
print("javis" , 3 ,      38*100)

#variables type can even change after they have been set
x = 4
x = "friday"
print(x)
#then will be preview "friday"

#data types(str,int,float)
p = str(3)
q = int(3)
r = float(3)
print(p) 
print(q)
print(r) # r will be 3.0

#other way to adding data type {ex- x=(type(3))}
m = (float(378))
n = (int(5))
print(m,n)
#how to correctly using variable names

 #A variable name must start with a letter or the underscore character
 #A variable name cannot start with a number 
 #A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
 #Variable names are case-sensitive (age, Age and AGE are three different variables)
 #A variable name cannot be any of the Python keywords.

#ex-camel case(myVariableName)
    #Pascal case-(MyVariableName)
    #snake case-(my_variable_name)

#how to output multiple variables
u = 1
v = 2
print(u,v)
print(u+v)

d = "torny"
e = "stark"
print(d,e) #with speces
print(d+e) #with out speces

#global variables/outside variables(global variables can be used by everyone/outside of function/other func)
G = "game"
 
def myfunc():
    print(G + "of throne")
myfunc()

#local variables/inside variables
g = "braking"
def myfunc():
 g = "BRAKING"
 print(g , "bad") 
myfunc()

print(g , "bad")

#how to create global variable inside a function
def myfunc():
 global l
 l="sherlock"
 print(l , "homes")
myfunc()
 
print(l , "HOMES") #for conform working global variable

#python data types
 
 #text- str
t= "mine"
print(str(t))
 #numeric types- int,float,complex
p= 34
print(int(p))
print(float(p))
print(complex(p))
 #sequence types- list,tuple,range
k= ["related", "nosy", "strict"]
print(list(k))
print(tuple(k))

e=range(10)
print(e)
print(list(e))
print(tuple(e))

#mapping type- dict
_mappingtype = {"name":"javis", "age":20}
print(dict(_mappingtype))
     #or
j=dict(name="javis,age=37")
print(dict(j))

#set types-set,frozenset
_settype={"javis","friday","techy"}
print(set(_settype))
_frozensettype=frozenset({"fishy","bossy","picky"})
print(frozenset(_frozensettype))

#boolean type-bool
_booleantype="true"
print(bool(_booleantype))

#binary types-bytes,bytearray,memoryview
_bytestype=b"hello"
print(bytes(_bytestype))
_bytearraytype=bytearray(6)
print(bytearray(_bytearraytype))
_memoryviewtype=memoryview(bytes(7))
print(memoryview(_memoryviewtype))
#to verify the type of any object in python,use the "print(type(x))"
VerifyNumbaricType=5.9
print(type(VerifyNumbaricType))
#ex for numbaric type
 #int-whole number,positive or negative,without decimals,of unlimited length
      #[1,234566,-5676]
 #float-positive or negative,containing one or more decimals,FLOAT CAN BE SCIENTIFIC NUM WITH 
 #AN"e/E" to indicate the power of 10
      #[1.02,1.0,-45.94]
_tt=2e3
_TT=3E2
print(_tt+_TT)
w=-87.7e-100 
print(w)
 #complex-written with a"j"
     #5+3j,-6j,8j

#type conversion
AA=2
BB=float(AA)     
print(AA) ; print(BB) ; print(type(AA)) ; print(type(BB))
#but can't convert complex num into another num type

#indicating random number{that is not func,it's built-in module}
import random
print(random.randrange(1,100))

#python casting
#int
XX=int(1)
YY=int(2.9)
ZZ=int("2")
print(XX) ; print(YY) ; print(ZZ)
#float
xx=float(1)
yy=float(2.9)
zz=float("4.8")
print(xx);print(yy);print(zz)
#str
X=str("s1")
Y=str(2)
Z=str(3.0)
print(X);print(Y);print(Z)
#quotes inside quotes
print("it's fishy to me") ; print('                 my best programe"javis" ')
#multiline string
_multiline="""i agree with you
i think so
i think so too
i don't really think so"""
print(_multiline)
#strings are arrays
GetTheCharacterAtPosition1="javis"
print(GetTheCharacterAtPosition1[1]) #remember that the first character has the possition 0
 
#looping through a string
for _looping in "javis":
    print(_looping)
#string length
_quantity="javis is my best programe"
print(len(_quantity))

#check string
txt="friday2.0 is my best programe"
print("is my" in txt)
#if 
txt="i will do my best"
if "will" in txt:
    print("yes,will is present")
txt="friday2.0 is my best programe"
print("cs" not in txt)
txt="javis is my best programe"
if "cs" not in txt:
    print("no,cs is not present")

#slicing
v="hello world"
print(v[6:11]) #positive indexing(not included x:)
print(v[0:])
print(v[:5])
print(v[-11:-6]) #negative indexing(not included :-x)

#modify strings 
#converting into upper case
WillModify="PhraSal VerbS"
print(WillModify.upper())
#converting into lower case
print(WillModify.lower())
#Remove Whitespace
whitespace="       my favorite pirate is jack sparrow       "
print(str(whitespace))
print(whitespace.strip())
#replace string
print(WillModify.replace("PhraSal","instead"))
#split string
_separator="hello.world"
print(_separator.split("."))
#you would be able to "string concatenation"


































































