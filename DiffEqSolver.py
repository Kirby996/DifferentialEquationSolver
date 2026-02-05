from sympy import symbols, diff

#Types of Differential Equations:

#Linear homogenous (do the exp() stuff)
#Linear non-homogenous (solve the forcings after doing the above)

#I'll add more later

a = 0
b = 0
c = 0
f = ""

order = int(input("Is your equation first-order or second order?: "))

#Solving methods

def firstOrderHomo(term1, term2, forcing):
    term1 

# Body starts here

if order == 1:
    print("Format: ay' + by = f(t)")
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    f = input("Enter f(t): ")

    if f == "0": firstOrderHomo(a, b, f)
elif order == 2:
    print("Format: ay'' + by' + cy = f(t)")
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = int(input("Enter c: "))
    f = input("Enter f(t): ")
else:
    print("That is not a valid option.")