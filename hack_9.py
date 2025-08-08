"""
text: {"foo":"fookziman","bar":"barziman"} output => {"Foo":"Fooziman"}
"""


def fn_hack_9(s):
    
    nuevo_diccionario = {}      # Creo un diccionario vacío para guardar nuestro resultado.
    
    if "foo" in s:      # Paso 2: Verificar si la clave 'foo' existe en el diccionario original 's'. Si 'foo' no está, el diccionario resultante quedará vacío, lo cual es implícito en el ejemplo.
        
        valor_original = s["foo"] # Obtener el valor asociado a la clave 'foo'.Esto nos da "fookziman"
        
        nueva_clave = "Foo" # Transformar la clave."foo" se convierte en "Foo" (la primera letra en mayúscula).
        
        valor_sin_k = valor_original.replace("k", "") # Para quitar la 'k' de "fookziman", podemos reemplazarla.
        
        nuevo_valor = valor_sin_k[0].upper() + valor_sin_k[1:] # Tomamos la primera letra y la ponemos en mayúscula. Tomamos el resto de la palabra (desde la segunda letra en adelante) y unimos el resto de la palabra (valor_sin_k[1:])
        
        nuevo_diccionario[nueva_clave] = nuevo_valor # Añadir la nueva clave y el nuevo valor al diccionario resultante.
        
    
    return nuevo_diccionario # Devolver el diccionario transformado.



print(fn_hack_9({"foo":"fookziman","bar":"barziman"}))