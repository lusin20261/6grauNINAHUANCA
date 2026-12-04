print("====BIENVENIDO A MI CALCULADORA======")
while True:
    print("")
    print("¿que operacion debes realizar?")
    print("1. sumar")
    print("2. restar ")
    print("3. nultiplicar")
    print("4. division ")
    print("5. potencia ")
    print("6. radicacion")
    print("salir")
    print("=========================")

    opcion = input("elige una opcion: ")

    if opcion == "1":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa segundo numero: ")
        num2 = int(num2)
        print("el resultado de la resta es:",num1 - num2)