'''
    operacion de multiplicacion de a x b utilizando sumas
    a=3
    b=4
    salida: 3+3+3+3=12      
'''

a = 3
b = 4
tem = ""
x = 0
resultado = 0

while x< b:
    x+=1
    resultado+=a
    tem+=str(a)
    if x<b:
        tem+="+"
    else:
        tem+="=" + str(resultado)

print(tem)