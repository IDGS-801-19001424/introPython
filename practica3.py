'''
    Imprimir la tabla de multiplicar del x  utilizando ciclo for

    dame = x 
    7 x 1 = 7
    7 x 2 = 14
    7 x 3 = 21
    .
    .
    7 x 10 =70

'''
numero = int(input("INgresa numero: "))

for i in range(1, 11):
    resultado = numero * i
    
    print(f"{numero} x {i} = {resultado}")