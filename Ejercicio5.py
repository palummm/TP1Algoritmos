#Desarrollar una función que permita convertir un número romano en un número decimal.

def romano(s, valores=None):
    #Inicializamos diccionario solo en la primer llamada
    if valores is None:
        valores = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

    if len(s) == 0:
        return 0
    if len(s) == 1:
        return valores[s[0]]
    
    #Extraemos los valores de las dos primeras letras
    actual = valores[s[0]]
    siguiente = valores[s[1]]
    
    #Bifurcacion
    #Resta
    if actual < siguiente:
        # Pasamos el diccionario a la siguiente llamada
        return (siguiente - actual) + romano(s[2:], valores)
    #Suma
    else:
        #Pasamos el diccionario a la siguiente llamada
        return actual + romano(s[1:], valores)
print(" El numero romano (XIV) en decimal:", romano("XIV"))
print(" El numero romano (XXV) en decimal:", romano("XXV"))

#El problema de la mochila Jedi
