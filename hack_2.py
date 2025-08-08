"""
generic script

text: "fooziman" output => "fzmn" 
text: "barziman" output => "brzmn" 
text: "qux" output => "qx" 
"""


def fn_hack_2(s):                   # Defino una función llamada 'fn_hack_2' que toma un único argumento 's'. la S representará la cadena de texto de entrada ej: fooziman, barziman, o calquier otro nombre o cadena que yo coloque
    result = s                      # Inicializo una variable 'result' con el mismo valor de la cadena de entrada 's'. Esto será modificado
    vowels = ["a","e","i","o","u"]  # Creo una lista llamada 'vowels' que contiene todas las letras vocales minúsculas. Esta lista se usará para verificar si una letra es una vocal.
    _str = []                       # Inicializo una lista vacía llamada '_str'. Esta lista se utilizará para almacenar las consonantes (letras que no son vocales), a medida que se procesa la cadena de entrada.
    
    for txt in result:              # Inicia un bucle 'for' que itera sobre cada carácter individual en la cadena 'result' (que es 's' inicialmente). En cada iteración, el carácter actual se asigna a la variable 'txt'.
        if txt not in vowels:       # Comprueba si el carácter actual ('txt') no está presente en la lista 'vowels'. Es decir, si 'txt' es una consonante.
          _str.append(txt)          # Si el carácter es una consonante (la condición 'if' es verdadera), y entonces se añade a la lista '_str'.
          
    result = "".join(_str)          # Fuera del bucle 'for', esta línea toma todos los caracteres que se acumularon en la lista '_str' (que son solo las consonantes) y los une para formar una nueva cadena de texto única. El "".join() es un método de cadena que concatena los elementos de una lista sin ningún separador entre ellos. El resultado de esta unión se asigna de nuevo a la variable 'result'.
    return result                   # La función devuelve la cadena 'result', que ahora contiene la cadena original sin ninguna vocal.

#print(fn_hack_2("fooziman"))        #pruebo los print con cadade texo al cual le quiero remover las vocales

#print(fn_hack_2("barziman"))

#print(fn_hack_2("qux"))

#print(fn_hack_2("miguel"))