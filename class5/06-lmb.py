# def add(x,y):
#     return x+y

# add(2,2)

# Syntax lambda arguments: expressions
add = lambda x,y: x + y

print(add(2,2))


# short syntax for if
if True:
    print("I am true")
else:
    print("I am false")

short = "I am true" if True else "I am Else"

a,b,c = "Ali"
print(a,b,c)

a,b,c,d,e = "Ali y"
print(a,b,c,d,e )

a,_,c = "Ali", "Ahmed", "Uzair"
print(a,c)

a,b,*c = "Ali", "Ahmed", "Uzair", "Akrima"
print(a,b,c)

a,*b,c = "Ali", "Ahmed", "Uzair", "Akrima", "Usama"
print(a,b,c)

#value swaping
a,b = b,a
print(a,b)