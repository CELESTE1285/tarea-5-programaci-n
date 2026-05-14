#tablas de multiplicar usando ciclo for
#solicitar datos al usuario

from programación import multiplicacion

limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicación: "))
#variable controlada de tablas
tabla = 1
#ciclo for para generar tablas de multiplicar
for tabla_begin in range(tabla, limite_tablas + 1):
    print("\n----------------------")
    print("\n tablas del #", tabla_begin + 1)
    #print(!\nTabla del: {Tabla_begin + 1}")
    print("\n----------------------")
    #ciclo interno para generar multiplicaciones internas
    for multiplicación in range(1, limite_multiplicacion + 1):
        resultado = tabla_begin * multiplicacion
        print(tabla_begin, "*", multiplicacion, "=", resultado)
print("\nTablas generadas correctamente...")


#generacion de tablas con ciclo while
#mientras se cumple sentencias entonces ocrre una funcion
#solicitar datos al usuario
limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: " ))
#variable controladora de tablas
tabla = 1
#ciclo while para generar tablas
while tabla < limite_tablas + 1:
    print("\n----------------------")
    print("\n tablas del #", tabla)
    print("\n----------------------")
    #variable controladora de multipicaciones
    multiplicaion = 1
    #ciclo para multiplicar
    while multiplicacion <= limite_multiplicacion:
        resultado = tabla * multiplicacion
        print(tabla, "*", multiplicacion, "=", resultado)
        multiplicacion += 1
    tabla += 1
print("\nTabla generada correctamente...")

#GENERACION DE TALAS USANDO CICLO DO WHILE
#SOLICITUD DE DATOS AL USUARIO
limite_tablas = int(input("Ingrese la tablas: "))
limite_multiplicacion = int(input("Ingrese la multiplicacion: "))
#variable controladora de tablas
tabla = 1
#GENERACION UTILIZANDO ESTRUCTURA HACER - MIENTRAS
#do{ - estado
#}while(sentencia lógica)
while True:
    print("\n----------------------")
    print("\n tablas del #", tabla)
    print("\n----------------------")
    multiplicacion = 1
    #ANIDADO EL CICLO DO WHILE PARA MULTIPLICACIONES
    while True:
        resultado = tabla * multiplicacion
        print(tabla, "*", multiplicacion, "=", resultado)
        multiplicacion += 1
    #CIERRE DEL DO WHILE ORIGINAL
        if multiplicacion > limite_multiplicacion:
            break
        tabla += 1
        #CIERRRE CON VALIDACION PARA EL LIMITE DE TABLAS
        if tabla >limite_tablas:
            break
    print("\nTabla generada correctamente...")