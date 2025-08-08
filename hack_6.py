"""
generic script

["1","-"] => type string
["0"] => type string

text: ["a","b","c","d","e"] output => ["1","-","3","-","5"]
text: [] output => ["0"] 
"""


def fn_hack_6(s):
                        # Paso 1: Manejar el caso de la lista vacía. 
    if not s:            # 'not s' es una forma concisa de decir 'si la lista está vacía'   
        return ["0"]    # Si la lista de entrada 's' no tiene ningún elemento, devolvemos ["0"].
   
    result = []         # Esta lista irá acumulando los números y los guiones.
    
    contador_impar = 1  # 'contador_impar' nos ayudará a generar los números 1, 3, 5, etc.

    for i in range(0, len(s), 2):   # Recorremos la lista de entrada 's' para ver cada elemento. Pero solo nos interesan los elementos en posiciones impares (el 1ro, 3ro, 5to). Por eso, avanzamos el índice 'i' de 2 en 2.
        result.append(str(contador_impar))  # Convertimos el 'contador_impar' a texto (string) y lo añadimos al resultado.

        if (i + 2) < len(s):    # Añadimos un guion sólo si no estamos en el último elemento que vamos a procesar. 'i + 2' sería la posición del siguiente elemento que procesaríamos. Si 'i + 2' es menor que la longitud total de la lista, significa que hay más elementos después.
            result.append("-")
        contador_impar += 2     #Aumentar el contador impar para la siguiente vez. Siempre lo aumentamos en 2 para pasar de 1 a 3, de 3 a 5, etc.

    return result

print(fn_hack_6(["a","b","c","d","e"]))
print(fn_hack_6([]))