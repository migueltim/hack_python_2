"""
generic script

text: ["a","b","c","d","e"] output => ["e-5","d-4","c-3","b-2","a-1"]
text: ["a","b","c"] output => ["c-3","b-2","a-1"]
text: ["a","b","c","d"] output => ["4","3","2","1"]
text: ["a","b"] output => ["2","1"]
"""


def fn_hack_8(s):
    
    n = len(s)      # Obtener la longitud de la lista de entrada.
    result = []     # Crear una lista vacía donde guardaremos el resltado.

    es_par = (n % 2 == 0) # Determinar si la longitud de la lista es par o impar. Usamos el operador módulo (%) para ver si el resto de dividir por 2 es 0 (par) o 1 (impar).

    for i in range(n - 1, -1, -1): # Recorremos la lista de entrada 's' en orden inverso. Empezamos desde el último elemento (n-1), vamos hasta el -1 (justo antes del primero) y restamos 1 en cada paso para ir hacia atrás.
       
        posicion_original = i + 1 # La posición del elemento actual en la lista original (empezando desde 1). Por ejemplo, si 'i' es 4 (el último elemento), su posición original es 5 (4 + 1).
        
        if es_par:          # Aplicamos la lógica según si la longitud de la lista original es par o impar. Si la longitud es PAR, solo añadimos el número de posición.
            
            result.append(str(posicion_original)) # Convertimos el número a texto (string).
        else:               # Si la longitud es impar, unimos el carácter con su número de posición y un guion.
    
            result.append(f"{s[i]}-{posicion_original}")    # El carácter es s[i] y el número es 'posicion_original'.
            
    return result

print(fn_hack_8(["a","b","c","d","e"]))
print(fn_hack_8(["a","b","c"]))
print(fn_hack_8(["a","b","c","d"]))
print(fn_hack_8(["a","b"]))