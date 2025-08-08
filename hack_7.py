"""
generic script

["1",2] => type string & type int
[0] => type int

text: ["a","b","c","d","e"] output => ["1",2,"3",4,"5"]
text: [0] output => [0] 
"""


def fn_hack_7(s):
   
    if s == [0]:            # Si la lista de entrada 's' es exactamente [0], la devolvemos sin cambios.
        return [0]
    
    resul = []          # Aquí acumularemos los números (como texto o como entero).
    
    valor_actual = 1        # nos ayudará a generar los números 1, 2, 3, 4, 5, etc.
    
    for _ in s:                    # Recorremos la lista de entrada 's' para ver cada elemento. Usamos '_' porque no nos importa el valor de 'a', 'b', 'c', sino lo que sea el elemento, solo nos interesa su posición.
        if valor_actual % 2 != 0:                # Si 'valor_actual' es impar, lo convertimos a texto (string).'% 2 != 0' significa "si el resto de dividir por 2 no es 0" (es decir, es impar)
            resul.append(str(valor_actual)) # Convertimos el número a texto con str()
        
        else:                               # Si 'valor_actual' es par, lo añadimos como un número entero.
            resul.append(valor_actual) # Lo añadimos directamente como número
            
        valor_actual += 1 # Aumentar el 'valor_actual' para el siguiente elemento. Siempre lo aumentamos en 1 para pasar de 1 a 2, de 2 a 3, etc.
        
    return resul

print(fn_hack_7(["a","b","c","d","e"]))
print(fn_hack_7([0]))