es_0 = 0
es_positivo = 0
es_negativo = 0
cuantos_numeros_son = 0
while True:
    try:
        entrada = input("introduce un numero (q para salir): ")
        if entrada.lower() == "q":
            print("haz salido")
            break 
        entrada = int(entrada)
        if entrada == 0:
            es_0 += 1
        elif entrada >= 1:
            es_positivo += 1
        else:
            es_negativo += 1 
        cuantos_numeros_son += 1
    except ValueError:
        print("debes introducir un numero valido")
print(f"has introducido {cuantos_numeros_son} numeros")
print(f"escribiste {es_0} ceros")
print(f"escribiste {es_positivo} numeros positivos")
print(f"escribiste {es_negativo} numeros negativos")