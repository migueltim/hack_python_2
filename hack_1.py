"""
generic script

text: "fooziman" output => "fOozIman" 
text: "qux" output => "qUx" 
text: "eq" output => "eq" 
"""


def fn_hack_1(s):
    result = s       # Guardamos una copia de la palabra original en una variable llamada 'result'.
    _ls = []         # Creamos una "caja vacía" (_ls es por "lista") donde iremos guardando las partes de la palabra que vayamos procesando.

    txt_ls = [result[i:i+3] for i in range(0, len(result), 3)]   #Dividir la palabra en grupos de tres letras. "fooziman" se convierte en ["foo", "zim", "an"].
                              #la i tomará un valor que esté dentro de la longitud de result, desde 0 hasta3
    for txt in txt_ls:              #Revisar cada grupo de letras, toma cada pedazo de la "caja" txt_ls uno por uno.
       if len(txt) % 2 != 0:       #Si la longitud del pedazo (txt) es impar (ej. 1, 3, 5, etc.)
          content = f"{txt[0]}{txt[1].upper()}{txt[2]}"  # Toma la primera letra tal cual (txt[0]). Toma la segunda letra (txt[1]) y la pone en MAYÚSCULA (.upper()). Toma la tercera letra tal cual (txt[2]).
          _ls.append(content)     #Guarda este pedazo modificado en nuestra "caja de resultados" (_ls).
       else:
          _ls.append(txt)    # Si el pedazo NO tiene 3 letras (ej. "an" que tiene 2, un número par), lo deja tal cual y lo guarda en la "caja de resultados" (_ls) sin cambiarlo.
    result = "".join(_ls)    # Una vez que ha procesado todos los pedazos, los une de nuevo en una sola palabra.
    return result

print(fn_hack_1('fooziman'))
print(fn_hack_1('qux'))
print(fn_hack_1('eq'))