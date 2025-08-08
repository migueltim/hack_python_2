"""
generic script

text: "fooziman" output => "oozima" 
text: "barziman" output => "arzima" 
text: "qux" output => "qux" 
"""


def fn_hack_4(s):
    if len(s) <= 4:             # Verificamos si la longitud de la cadena es lo suficientemente grande como para eliminar el primer y último carácter.
         return s               # Si la cadena tiene 4 o menos caracteres (ej. "qux"),no podemos quitarle los extremos y debe permanecer igual.         
                       
    else:                       # Usamos el slicing de cadenas para obtener una subcadena que va desde el segundo carácter (índice 1) hasta el penúltimo carácter (índice -1).                         
        result = s[1:-1]        # [1:-1] significa "desde el índice 1 (el segundo carácter) hasta el índice -1 (el último carácter NO incluido)".
        return result
    

# print(fn_hack_4("fooziman"))
# print(fn_hack_4("barziman"))
# print(fn_hack_4("qux"))