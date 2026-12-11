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
    
def unidadesw_area(equipos, mantenimiento, area):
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