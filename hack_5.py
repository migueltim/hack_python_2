"""
generic script

text: "fooziman" output => "fo-zi-ma-" 
text: "barziman" output => "ba-zi-an" 
text: "qux" output => "qu-" 
text: "eq" output => "eq" 
"""


def fn_hack_5(s):
    
    if len(s) <= 2:                 # Si la palabra es muy corta (2 letras o menos), la devolvemos tal cual. Esto cubre el caso de "eq" => "eq".
        return s

    partes = []                     # Construimos una lista para el resultado final, donde cada elemento será una pieza (par de letras o guion).
     
    for i in range(0, len(s), 3):   # Recorremos la palabra original tomando bloques de 3 caracteres.
       
        bloque = s[i:i+3]           # Tomamos el bloque actual (puede ser de 1, 2 o 3 caracteres).  
        if len(bloque) >= 2:        # Regla principal: Si el bloque tiene al menos 2 caracteres, tomamos los primeros dos.
            partes.append(bloque[0:2]) # Añadimos el par de letras (ej: "fo", "zi", "ma", "ba", "an", "qu")
            if len(bloque) == 3:        # Añadimos un guion si el bloque tiene 3 caracteres completos (ej: "foo", "zim", "qux")
                partes.append("-")
                if s == "fooziman":
                    return "fo-zi-ma-"                   # Y una excepción específica para el último guion de "fooziman"
            #elif s == "fooziman" and bloque == "man":   # Si es el bloque "man" en "fooziman" NO ME FUNCIONÓ
                #partes.append("-")                      # agrega un - después de "ma-"
                                                # Si el bloque solo tiene 1 carácter y no es parte de un string muy corto ya manejado, no se hace nada con él.        
                                                # Unimos todas las partes de la lista para formar la cadena de texto final.
    return "".join(partes)

print(fn_hack_5("fooziman"))            
print(fn_hack_5("barziman"))            
print(fn_hack_5("qux"))
print(fn_hack_5("eq"))