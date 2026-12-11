equipos = {
    "ME001" : ["Ecografia Digital", "imagenologia", "Siemens", "avanzado", True, "MedTech"],
    "ME002" : ["Monitor ECG", "cardiologia", "Philips", "intermedio", False, "CardioSup"],
    "ME003" : ["Ventilador UCI", "neumologia", "Dranger", "avanzado", True, "ClinicPro"],
    "ME004" : ["Tensiometro Digital", "medicina_general", "Omron", "basico", False, "MedBasic"],
    "ME005" : ["Lampara Quirurgica", "cirugia", "Trumpf", "avanzado", True, "SurgEquip"],
    "ME006" : ["Oximetro Portatil", "medicina_general", "Masimo", "basico", False, "MedBasic"],
}

mantenimiento = {
    "ME001" : [250000, 3],
    "ME002" : [120000, 0],
    "ME003" : [380000, 2],
    "ME004" : [45000, 8],
    "ME005" : [290000, 1],
    "ME006" : [35000, 10]
}

def leer_opciones():
    while True:
        try:
            opcion = int(input("ponga una opcion: "))
            if 1<= opcion <=6:
                return opcion
        except ValueError:
            pass
        print("escoja una opcion de las que hay")

def validar_texto(texto):
    return texto.strip() !=""

def validar_sn(valor):
    return valor == "s" or valor == "n"

def validar_tipo(valor,permitidos):
    for tipo in permitidos:
        if valor == tipo:
            return True
    return False

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave ==codigo:
            return True
        return False
    
def unidades_area(equipos, mantenimiento, area):
    total = 0
    for codigo in equipos:
        if equipos [codigo][2].lower() == area.lower():
            total += mantenimiento [codigo][1]
    print("total de unidades: ", total)

def buscar_precio(equipos, mantenimiento, p_min, p_max):
    resultados =[]
    for codigo in mantenimiento:
        if p_min <=mantenimiento[codigo][0] <= p_max and mantenimiento [codigo][1] > 0:
            resultados.append(equipos[codigo][0] + "--" + codigo)
    resultados.sort()
    if len(resultados) ==0:
        print("no hay nada en ese rango")
    for resultado in resultados:
        print(resultado)

def actualizar_precio(mantenimiento, codigo, nuevo_precio):
    if buscar_codigo(mantenimiento, codigo):
        mantenimiento[codigo][0]= nuevo_precio
        return True
    return False

def agregar_equipos(equipos, mantenimiento, codigo, nombre, area, marca, clasificacion, requiere_calibracion, proveedor, costo_revision, unidades_disponibles):
    if buscar_codigo(equipos, codigo) or buscar_codigo(mantenimiento, codigo):
        return False
    equipos[codigo]=nombre
    mantenimiento[codigo]=[area, marca, clasificacion, requiere_calibracion, proveedor, costo_revision, unidades_disponibles]
    return True

def eliminar_equipos(equipos, mantenimiento, codigo):
    if buscar_codigo(equipos, codigo) and buscar_codigo(mantenimiento, codigo):
        return True
    return False

while True:
    print("1. unidades por area")
    print("2. busqueda de equipos por rango de precio")
    print("3. actualizar precio de equipo")
    print("4. agregar equipo")
    print("5. eliminar equipo")
    print("6. salir")
    opcion=leer_opciones()
    if opcion ==1:
        criterio=input("plataforma: ").string()
        unidades_area(nombre, area, marca)
    elif opcion == 2:
        while True:
            try:
                p_min=int(input("minimo: "))
                p_max=int(input("maximo: "))
                if 0<= p_min<=p_max:
                    break
                print("incorrecto, rango invalido")
            except ValueError:
                print("tiene que poner numero entero")
        buscar_precio(nombre, area, p_min, p_max)
    elif opcion ==3:
        seguir="s"
        while seguir == "s":
            codigo=input("codigo: ").strip().upper()
            try:
                precio=int(input("nuevo precio: "))
                if precio <=0:
                    print("precio no aceptado")
                elif actualizar_precio(area, codigo, precio):
                    print("precio actualizado")
                else:
                    print("no existe el codigo")
            except ValueError:
                print("ingrese un numero entero")
            seguir=input("actualizar otro (s/n): ").strip().lower()
            while not validar_sn(seguir):
                seguir=input("ingrese s o n: ").strip().lower
    elif opcion ==4:
        codigo=input("codigo: ").strip().upper()
        if not validar_texto(codigo) or buscar_codigo(nombre, codigo):
            print("codigo incorrecto")