# calculadora

proyecto final de programacion estructurada /// primer semestre

## ¿para que sirve?

sirve para hacer cuentas basicas y sacar tablas de multiplicar sin tener que calcular cada resultado a mano. puedes sumar, restar, multiplicar, dividir o elegir un numero y decir hasta donde quieres ver su tabla.

## ¿como la abro en windows?

1. asegurate de tener python 3 instalado.
2. abre la carpeta **proyecto final entregable** en el explorador de archivos.
3. haz clic en la barra donde aparece la ruta de la carpeta, escribe `powershell` y presiona **enter**.
4. en la ventana que se abre, escribe `python calculadora.py` y presiona **enter**. si windows no reconoce `python`, prueba con `py calculadora.py`.

## ¿como se usa?

elige una opcion del menu y presiona **enter**. haz lo mismo despues de escribir cada numero que te pida el programa. para los decimales usa un punto, como en `2.5`.

- para sumar, elige `1` y escribe `7` y `2.5`. el resultado es `9.5`.
- para ver una tabla, elige `5` y escribe `3` y luego `4`. veras la tabla del 3 hasta `3 x 4 = 12`.
- para salir, elige `0`.

## ¿como esta hecho?

hay una funcion para sumar, una para restar, una para multiplicar y una para dividir. `main()` se encarga del menu y llama a las otras funciones segun lo que elijas.

### `main()` paso a paso

1. el ciclo `while` muestra el menu una y otra vez. en cada vuelta, `input()` lee la opcion que escribes y `.strip()` quita los espacios del principio y del final.
2. con `0`, `break` termina el ciclo. despues se imprime `baiiii` y el programa acaba.
3. con `1`, `2`, `3` o `4`, `realizar_operacion()` pide dos numeros, llama a la funcion de la cuenta elegida y muestra el resultado.
4. con `5`, `pedir_numero()` pide el numero de la tabla, `pedir_limite()` pregunta hasta donde quieres llegar y `tabla_multiplicar()` muestra la tabla.
5. si escribes otra opcion, aparece un aviso y vuelve el menu.
6. `try` y `except` permiten reaccionar si algo sale mal. si intentas dividir entre cero, aparece el aviso y vuelve el menu. si presionas `ctrl+c` o se cierra la entrada de datos, el ciclo termina.

### los otros ciclos

- `pedir_numero()` repite la pregunta si escribes algo que no se puede leer como numero. cuando recibe un numero valido, `return` lo devuelve y termina la funcion.
- `pedir_limite()` repite la pregunta hasta que escribes un numero entero mayor que cero. por ejemplo, si escribes `0` o `2.5`, te lo pide otra vez.
- `tabla_multiplicar()` usa un ciclo `for` que va de `1` hasta el limite. en cada vuelta llama a `multiplicar()` e imprime una linea. `range(1, limite + 1)` lleva `+ 1` porque `range()` deja fuera el numero final.

### las dos lineas del final

`if __name__ == "__main__":` comprueba si abriste el programa con `python calculadora.py`. en ese caso, la siguiente linea llama a `main()` y muestra el menu. si usas `import calculadora` desde otro archivo de python, puedes llamar a `calculadora.sumar(7, 2.5)` sin abrir el menu.
