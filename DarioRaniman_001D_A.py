#===================
# validadores
#===================

def validar_texto_vacio(texto):
    return len(texto.strip())>0

def validar_numero_entero(numero):
    numero_entero = int(numero)

    if numero_entero > 0:
        return True
    else:
        return False

def validar_numero_unidades(unidad):
    unidad_entero = int(unidad)

    if unidad_entero >=0:
        return True
    else:
        return False

def buscar_codigo(diccionario, codigo):
    for clave in diccionario.items():
        if diccionario[clave] == codigo:
            return True
        else:
            return False
        
#========================
# ver menu y leer opcion
#========================

def ver_menu():
    print("========== MENU PRINCIPAL ==========")
    print("1.unidades por categoria")
    print("2.busqueda de herramientas por rango de precio")
    print("3.actualizar precio de herramienta")
    print("4.agregar herramienta")
    print("5.eliminar herramienta")
    print("6.salir")

def leer_opcion():
    while True:
        try:
            opt = int(input("ingrese una opcion: "))
            if opt >=1 and opt <=6:
                return opt
            else:
                print("Error, ingrese una opcion acorde al menu")
        except ValueError:
            print("Error, ingrese un numero entero acorde al menu")

#========================
# Unidades por categoria
#========================

def unidades_por_categoria(categoria, herramientas, bodega):
    cant_unidades = 0
    for clave, datos in herramientas.items():
        if datos[1].lower() == categoria:
            cant_unidades += bodega[clave][1]
    
    if validar_numero_entero(cant_unidades):
        print(f"El total de unidades disponibles es: {cant_unidades}")
    else:
        print(f"no se encuentra unidades disponibles")
    

#================================================
# Busqueda de herramientas por rango de precio
#================================================

def busqueda_precio(p_min, p_max, bodega, herramientas):
    herramientas_rango = []
    for clave, datos in bodega.items():
        precio_bodega = bodega[0]
        if p_min <= precio_bodega <= p_max and bodega[datos][1] > 0:
            herramientas_rango = herramientas[clave]

    herramientas_rango.sort()
    for clave, datos in herramientas.items():
        print(f"las herramientas encontradas son: {herramientas_rango[0]}--{herramientas_rango[clave]}")

#========================
# Menu principal
#========================

def main():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    while True:
        ver_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("ingrese categoria a consultar: ").lower()
            unidades_por_categoria(categoria, herramientas, bodega)
        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("ingrese precio minimo: "))
                    p_max = int(input("ingrese precio maximo: "))
                except ValueError:
                    print("Error, debe ingresar un valor entero")
                    continue

                if p_min <= p_max and p_min>= 0 and p_max >= 0:
                    busqueda_precio(p_min, p_max, bodega, herramientas)
                    break
                else:
                    print("Error, el precio minimo debe ser menor o igual al precio maximo o debe ser mayor o igual a cero")
        elif opcion == 3:
            codigo = input("ingrese el codigo de la herramienta que desea actualizar: ")

        elif opcion == 4:
            codigo = input("ingrese el codigo: ")
            nombre = input("ingrese el nombre: ")
            categoria = input("ingrese la categoria: ")
            subcategoria = input("ingrese la subcategoria: ")
            marca = input("ingrese la marca: ")
            pais_origen = input("ingrese el pais de origen: ")
            es_electrica = input("es electrica (s/n): ")
            precio = int(input("ingrese el precio: "))
            unidades = int(input("ingrese cantidad de unidades: "))

        elif opcion == 5:
            codigo = input("ingrese el codigo de la herramienta que desea eliminar: ")

        elif opcion == 6:
            print("programa finalizado")
            break

main()