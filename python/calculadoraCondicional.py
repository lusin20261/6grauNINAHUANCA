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
    print("7. salir")
    print("=========================")

    opcion = input("elige una opcion: ")

    if opcion == "1":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa segundo numero: ")
        num2 = int(num2)
        print("el resultado de la resta es:",num1 - num2)

    elif opcion == "3":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input ("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la multiplicacion es:", num1 * num2)

    elif opcion == "4":
        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la division es:", num1 / num2)

    elif opcion == "5":
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la potencia es:", num1 ** num2)

    elif opcion == "6":
        num1 = input("ingresa el primer  numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la radicacion es:", num1 **(1/num2))

    elif opcion == "7":
         print("gracias por usar la calculadora!")
         break

    else:
        print("opcion incorrecta.Intenta nuevamente.")