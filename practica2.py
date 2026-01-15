'''
    Crear un programa que tenga un meni con las siguientes con las siguientes opciones:
    1. Suma
    2. Resta
    3. Multiplicacion
    4. Division
    5. Salir
    Cada opcion debe de ser una funcion diferente
'''
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "No se puede dividir entre cero"
    return a / b

opcion = ""

while opcion != "5":
    print("\n1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    
    opcion = input("Seleccione una opcion: ")
    
    if opcion in ["1", "2", "3", "4"]:
        n1 = float(input("Primer numero: "))
        n2 = float(input("Segundo numero: "))
        
        if opcion == "1":
            print("Resultado:", sumar(n1, n2))
        elif opcion == "2":
            print("Resultado:", restar(n1, n2))
        elif opcion == "3":
            print("Resultado:", multiplicar(n1, n2))
        elif opcion == "4":
            print("Resultado:", dividir(n1, n2))
            
    elif opcion == "5":
        print("Programa terminado.")
    else:
        print("Opcion invalida.")