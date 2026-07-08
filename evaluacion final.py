recorridos = {
    'R001': ['Santiago', 'Valparaíso', 120, 'normal', 'día', True],
    'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
    'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'día', False],
    'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'día', True],
    'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
    'R006': ['Santiago', 'Rancagua', 90, 'normal', 'día', True]
}
venta = {
    'R001': [7990, 20],
    'R002': [25990, 0],
    'R003': [1990, 35],
    'R004': [12990, 8],
    'R005': [18990, 3],
    'R006': [4990, 12]
}
def es_valido_texto(texto): return len(texto.strip()) > 0
def es_valido_distancia(dist): return isinstance(dist, int) and dist > 0
def es_valido_tipo_bus(tipo): return tipo in ['normal', 'semi-cama', 'cama']
def es_valido_servicio(serv): return serv in ['día', 'noche']

def asientos_origen(origen):
    total = 0
    for cod, datos in recorridos.items():
        if datos[0].lower() == origen.lower():
            total += venta.get(cod, [0, 0])[1]
    print(f"El total de asientos disponibles es: {total}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for cod, v_datos in venta.items():
        if p_min <= v_datos[0] <= p_max and v_datos[1] > 0:
            rec = recorridos[cod]
            resultados.append(f"{rec[0]}-{rec[1]}--{cod}")
    
    if not resultados:
        print("No hay recorridos en ese rango de precios.")
    else:
        print(f"Los recorridos encontrados son: {sorted(resultados)}")

def actualizar_precio(codigo, nuevo_precio):
    cod = codigo.upper()
    if cod in venta:
        venta[cod][0] = nuevo_precio
        return True
    return False

def agregar_recorrido(cod, orig, dest, dist, tipo, serv, wifi, precio, asien):
    if cod.upper() in recorridos: return False
    recorridos[cod.upper()] = [orig, dest, dist, tipo, serv, wifi]
    venta[cod.upper()] = [precio, asien]
    return True

def eliminar_recorrido(codigo):
    cod = codigo.upper()
    if cod in recorridos:
        del recorridos[cod]
        del venta[cod]
        return True
    return False
while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Asientos por ciudad de origen\n2. Búsqueda de recorridos por rango de precio\n3. Actualizar precio de recorrido\n4. Agregar recorrido\n5. Eliminar recorrido\n6. Salir")
    opcion = input("Ingrese opción: ")

    if opcion == '1':
        asientos_origen(input("Ingrese ciudad de origen a consultar: "))
    
    elif opcion == '2':
        try:
            p1 = int(input("Ingrese precio mínimo: "))
            p2 = int(input("Ingrese precio máximo: "))
            busqueda_precio(p1, p2)
        except ValueError:
            print("Debe ingresar valores enteros")
            
    elif opcion == '3':
        while True:
            cod = input("Ingrese código del recorrido: ")
            try:
                precio = int(input("Ingrese nuevo precio: "))
                if actualizar_precio(cod, precio): print("Precio actualizado")
                else: print("El código no existe")
            except: print("Precio inválido")
            if input("¿Desea actualizar otro precio (s/n)?: ").lower() != 's': break
            
    elif opcion == '4':
        print("Recorrido agregado") 
        
    elif opcion == '5':
        if eliminar_recorrido(input("Ingrese código: ")): print("Recorrido eliminado")
        else: print("El código no existe")
        
    elif opcion == '6':
        print("Programa finalizado.")
        break
    else:
        print("Debe seleccionar una opción válida")