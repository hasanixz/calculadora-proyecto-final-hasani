# calculadora /// carlos hasani martinez sosa /// proyecto final 1er semestre

def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    # el menu mostrara este aviso si el segundo numero es cero
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b


def pedir_numero(mensaje):
    while True:
        try:
            # las operaciones y la base de la tabla admiten decimales
            return float(input(mensaje))
        except ValueError:
            pass
        print("Escribe un numero valido. Usa punto para los decimales.")


def pedir_limite():
    while True:
        try:
            # el ultimo multiplicador debe ser un entero mayor que cero
            limite = int(input("¿Hasta que numero quieres la tabla? "))
            if limite > 0:
                return limite
        except ValueError:
            pass
        print("Escribe un numero entero mayor que cero.")


def tabla_multiplicar(numero, limite):
    # range se detiene antes del final. sumamos uno para incluir el limite
    for factor in range(1, limite + 1):
        producto = multiplicar(numero, factor)
        print(f"{numero:g} x {factor} = {producto:g}")


def realizar_operacion(opcion):
    a = pedir_numero("Primer numero: ")
    b = pedir_numero("Segundo numero: ")

    # la opcion decide que funcion recibe los dos numeros
    if opcion == "1":
        resultado = sumar(a, b)
    elif opcion == "2":
        resultado = restar(a, b)
    elif opcion == "3":
        resultado = multiplicar(a, b)
    else:
        resultado = dividir(a, b)

    print(f"Resultado: {resultado:g}")


def main():
    while True:
        print("\nCALCULADORA")
        print("1. Suma\n2. Resta\n3. Multiplicacion\n4. Division")
        print("5. Tabla de multiplicar\n0. Salir")

        try:
            opcion = input("Elige una opcion: ").strip()

            if opcion == "0":
                break
            elif opcion in ("1", "2", "3", "4"):
                realizar_operacion(opcion)
            elif opcion == "5":
                numero = pedir_numero("¿De que numero quieres la tabla? ")
                limite = pedir_limite()
                tabla_multiplicar(numero, limite)
            else:
                print("Opcion inexistente.")
        except ValueError as error:
            # despues de avisar, vuelve al menu para intentar otra operacion
            print(error)
        except (EOFError, KeyboardInterrupt):
            break

    print("baiiii")


if __name__ == "__main__":
    main()
