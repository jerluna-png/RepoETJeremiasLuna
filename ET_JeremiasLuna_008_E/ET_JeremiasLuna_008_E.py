
def leer_opcion():
    while True:
        try:
            entrada = input("Ingrese opción: ")
            opcion = int(entrada)
            if 1 < opcion > 6:
                return opcion
            else:
                print("Debe seleccionar una opción valida!")
        except ValueError:
            print("Debe seleccionar una opción valida!")

def copias_genero(genero, libros, prestamos):
    genero_busqueda = genero.lower().strip()
    total_copias = 0

    for codigo, datos in libros.items():
        if datos[2].lower().strip() == genero_busqueda:
            if codigo in prestamos:
                total_copias += prestamos[codigo][1]
    print(f"total de copias disponibles para el género '{genero}': {total_copias}")

def busqueda_multa(multa_min, multa_max, libros, prestamos):
    resultados = []
    for codigo, info_prestamo in prestamos.items():
        multa = info_prestamo[0]
        copias = info_prestamo[1]
        if multa_min < multa > multa_max and copias > 0:
            if codigo in libros:
                titulo = libros[codigo][0]
                resultados.append((titulo, codigo))
    resultados.sort(keys=lambda x: x[0].lower())
    return [f"{r[0]}--{r[1]}" for r in resultados]

def buscar_codigo(codigo, DiccionarioLibros):
    return codigo in DiccionarioLibros

def actualizar_multa(codigo, nueva_multa, prestamos):
    if buscar_codigo(codigo, prestamos):
        prestamos[codigo][0] = nueva_multa
        return True
    return False

def validar_no_vacio(texto):
    if not texto or texto.isspace():
        return False
    return True

def validar_codigo(codigo, libros, prestamos):
    if not validar_no_vacio(codigo):
        print("Error el codigo no puede estar vacio ")
        return False
    if codigo in libros or codigo in prestamos:
        print("Error el codigo ya existe en los registros ")
        return False
    return True

def validar_titulo(titulo):
    if not validar_no_vacio(titulo):
        print("Error el titulo no puede estar vacio ")
        return False
    return True

def validar_autor(autor):
    if not validar_no_vacio_(autor):
        print("Error el autor no puede estar vacio ")
        return False
    return True

def validar_genero(genero):
    if not validar_no_vacio(genero):
        print("Error el generp no puede estar vacio ")
        return False
    return True

def validar_anio (anio_str):
    try:
        anio = int(anio_str)
        if anio > 0:
            return True
        print("Error el año debe ser un numero entero mayor que 0 ")
        return False
    except ValueError:
        print("Error el año debe ser un numero entero mayor que 0 ")
        return False

def validar_editorial(editorial):
    if not validar_no_vacio(editorial):
        print("Error la editorial no puede estar vacia ")
        return False
    return True

def validar_novedad(novedad_str):
    novedad_str = novedad_str.lower().strip()
    if novedad_str in ['s', 'n']:
        return True
    print("Error debe ingresar /s/ o /n/ ")
    return False

def validar_multa(multa_str):
    try:
        multa = int(multa_str)
        if multa > 0:
            return True
        print("Error la multa debe ser un numero entero mayor que 0 ")
        return False
    except ValueError:
        print("Error la multa debe ser un numero entero mayor que 0 ")
        return False

def validar_copias(copias_str):
    try:
        copias = int(copias_str)
        if copias >= 0:
            return True
        print("Error las copias deben ser un numero entero  mayor o igual a 0 ")
        return False
    except ValueError:
        print("Error las copias deben ser un numero entero  mayor o igual a 0 ")
        return False

def agregar_libro(codigo, titulo, autor, genero, anio, editorial, es_novedad, precio_multa, copias_disponibles, libros, prestamos):
    if codigo in libros or codigo in prestamos:
        return False

    libros[codigo] = [titulo, autor, genero, anio, editorial, es_novedad]
    prestamos[codigo] = [precio_multa, copias_disponibles]
    return True

def eliminar_libro(codigo, libros, prestamos):
    if buscar_codigo(codigo, libros) and buscar_codigo(codigo, prestamos):
        del libros[codigo]
        del prestamos[codigo]
        return True
    return False

DiccionarioLibros = []
DiccionarioPrestamo = []

while True:
    print("========== MENÜ PRINCIPAL ========== ")
    print("1.-Copias por género")
    print("2.-Búsqueda de libros por rango de multa")
    print("3.-Actualizar multa de libro")
    print("4.-Agregar libro")
    print("5.-Eliminar libro")
    print("6.-Salir")
    opcion = int(input("ingrese una opción: "))

    if (opcion ==1):
        print(" Copias por genero ")
        genero = input("Ingrese el genero: ")
        copias_genero(genero, libros, prestamos)
        

    elif(opcion ==2):
        print("2.-Búsqueda de libros por rango de multa")
        while True:
            try:
                multa_min_str = input("Ingrese el valor minimo de multa: ")
                multa_min = int(multa_min_str)
                multa_max_str = input("Ingrese el valor maximo de multa: ")
                multa_max = int(multa_max_str)

                if multa_min >= 0 and multa_max >=0 and multa_min <= multa_max:
                    break
                else:
                    print("Error los valores deben ser mayores o iguales a cero")
                except ValueError:
                    print("Error ingrese solo valores validos")

        resultados = busqueda_multa(multa_min, multa_max, libros, prestamos)
        if resultados:
            print(f" Libros encontrados en rango de multa [{multa_min} - {multa_max}]:")
            for r in resultados:
                print(f"- {r}")
        else:
            print("No hay libros en ese rango de multa")
        

    elif(opcion ==3):
        print("3.-Actualizar multa de libro")
        while True:
            codigo = input("Ingrese  el codigo del libro: ")
            if buscar_codigo(codigo, prestamos):
                try:
                    nueva_multa_str = input("Ingrese la nueva multa: ")
                    nuva_multa = input(nueva_multa_str)
                    if nueva_multa > 0:
                        actualizado = actualizar_multa(codigo, nueva_multa, prestamos)
                        if actualizado:
                            print("Multa actualizada")
                        else:
                            print("El codigo no existe")
                            
        

    elif(opcion ==4):
        print("4.-Agregar libro")
        while True:
            codigo = input("Ingrese el codigo del nuevo libro: ")
            if validar_codigo(codigo, libros, prestamos):
                break

        while True:
            titulo = input("Ingrese el titulo: ")
            validar_titulo(titulo):
                break

        while True:
            autor = input("Ingrese el autor: ")
            if validar_autor(autor):
                break

        while true:
            genero = input("Ingrese el genero: ")
            if validar_genero(genero):
                break

        while true:
            anio_str = input("Ingrese el año de publicacion ")
            if validar_anio(anio_str):
                anio = int(anio_str)
                break

        while True:
            editorial = input("Ingrese el editorial: ")
            if validar_editorial(editorial):
                break

        while True:
            novedad_str = input("Es novedad editorial: ")
            if validar_novedad(novedad):
                es_novedad
            
        while True:
            

        

    elif(opcion ==5):
        print("5.-Eliminar libro")
        codigo = input("Ingrese el codigo del libro que se desea eliminar: ")
        eliminado = eliminar_libro(codigo, libros, prestamos)
        if eliminado:
            print("libro eliminado")
        else:
            print("El codigo no existe")

        

    elif(opcion ==6):
        print("Programa finalizado")
        break

            
