#El problema de la mochila Jedi

def usar_la_fuerza(mochila, objetos_sacados=0):
    # si La mochila está vacia
    if len(mochila) == 0:
        return False, objetos_sacados
    
    # a. miramos el primer objeto
    objeto_actual = mochila[0]
    
    # b. si es el sable de luz
    if objeto_actual == "sable de luz":
        return True, objetos_sacados + 1
        
    # si No era el sable. 
    else:
        return usar_la_fuerza(mochila[1:], objetos_sacados + 1)

# c. vector de objetos en la mochila
mochila_jedi = ["mapa", "sable de luz","comida", "brujula"]
exito, cantidad = usar_la_fuerza(mochila_jedi)

print("\n--- Solución ---")
print(f"¿Encontró el sable?: {exito}")
print(f"Objetos sacados: {cantidad}")