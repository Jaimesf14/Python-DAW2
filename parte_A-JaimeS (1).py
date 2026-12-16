from datetime import date
import os
import pandas as pd
# Variables necesarias para recorrer el excel
nombre_archivo="PR01 Datos.xlsx"
nombre_hoja = "Alumnos"
datos = {}

# FUNCIONES ALUMNOS
def validar_correo(correo):
    """Compruebo si el correo contiene @g.educaand.es"""
    return "@g.educaand.es" in correo

def alta_alumno(datos):
    """Registro un nuevo alumno introduciendo sus datos personales, lo añado a un grupo, creo un id y un email corporativo y le asigno las asignaturas correspondientes a su grupo"""
    # Pido los datos del alumno
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    telefono = input("Teléfono: ")
    email_personal = input("Correo personal: ")
    grupo = input("Grupo (DAW1/DAW2): ").upper()
    # HAgo un bucle por si el grupo no es uno de esos dos, que lo siga pidiendo hasta que sea correcto
    while grupo not in ["DAW1", "DAW2"]:
        print("Grupo incorrecto.")
        grupo = input("Grupo (DAW1/DAW2): ").upper()

    # Para crear el id obtengo la lista de alumnos, y si el alumno es del grupo uno pongo ALU1 o si es del dos pongo ALU2
    alumnos = datos["Alumnos"]
    if grupo == "DAW1":
        prefijo = "ALU1"
    else:
        prefijo = "ALU2"

    # Creo una lista vacia, recorro los alumnos, compruebo si tiernen el prefijo y obtengo el numero que tienen a partir de la cuarta posicion([3:]), y lo añado a numeros.
    numeros = []
    for alumno in alumnos:
        if alumno["id_persona"].startswith(prefijo):
            numeros.append(int(alumno["id_persona"][3:]))

    # Si la longitud de numeros es mayor a 0, cogo el numero mayor y le sumo 1; y si no es mayor a 0 creo uno (el 01) a partir de la cuarta posicion.
    if len(numeros) > 0:
        nuevo_numero = max(numeros) + 1
    else:
        nuevo_numero = int(prefijo[3:] + "01")
    # Creo el id a partir de alu y del numero nuevo
    id_persona = "ALU" + str(nuevo_numero)

    # Creo el correo corporativo a partir de al, el numero nuevo y g.educaand.es
    email_corporativo = "al" + str(nuevo_numero) + "@g.educaand.es"

    # Una vez hecho esto, creo un diccionario con los datos del alumno nuevo, y lo añado a alumnos
    nuevo_alumno = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": str(date.today()),
        "fecha_salida": "",
        "grupo_actual": grupo,
        "curso_academico": "2025-2026"
    }
    datos["Alumnos"].append(nuevo_alumno)

    # Recorro las asignaturas para buscar las asignaturas especificas de cada grupo
    for asignatura in datos["Asignaturas"]:
        if asignatura["grupo"] == grupo:
            # Una vez encontradas las asignaturas añado el los datos requeridos a la hoja de notas(id_alumno, id_asignatura, grupo...)
            nueva_nota = {
                "curso_academico": "2025-2026",
                "id_alumno": id_persona,
                "grupo": grupo,
                "id_asignatura": asignatura["id_asignatura"],
                "trimestre_1": "",
                "trimestre_2": "",
                "evaluacion_final_1": "",
                "evaluacion_final_2": ""
            }

            datos["Notas"].append(nueva_nota)
    # Hago prints para comprobar que el registro ha funcionado.
    print("El alumno se ha registrado correctamente")
    print(f"ID del alumno registrado: {id_persona}")
    print(f"Grupo: {grupo}")
    print(f"Email_corporativo: {email_corporativo}")

def baja_alumno(datos):
    id_alumno = input("Introduzca el id del alumno que quieres dar de baja: ").upper()
    #Creo esta variable para saber si exixte la id
    existe = False
    # Compruebo si coincide el id, y si coincide, que el alumno no tenga fecha de salida
    for alumno in datos["Alumnos"]:
        if alumno["id_persona"] == id_alumno:
            existe = True
            print(f"Alumno: {alumno['nombre']} {alumno['apellidos']}")
            if alumno["fecha_salida"]:
                print("El alumno ya está dado de baja.")
            #Si el alumno no tiene fecha de salida, le añado la fecha actual a la fecha de salida. 
            else:
                alumno["fecha_salida"] = str(date.today())
                print(f"El alumno {alumno['nombre']} {alumno['apellidos']} se ha dado de baja correctamente.")
                print(f"Fecha de salida del alumno: {alumno['fecha_salida']}.")
            

    if existe == False:
        print("Ese id no corresponde a ningun alumno.")

# Alerta de falta de alumnos
def alerta_alumnos(datos):
    """Muestra un mensaje de alerta si en un grupo hay menos de diez alumnos."""
    alumnos = datos["Alumnos"]
    daw1 = 0
    daw2 = 0
    for alumno in alumnos:
        if alumno["grupo_actual"] == "DAW1":
            daw1 += 1
        elif alumno["grupo_actual"] == "DAW2":
            daw2 += 1
    if daw1 < 10:
        print(f"[!] ALERTA: Faltan alumnos en DAW1 (Actual: {daw1} / Mínimo: 10).")

    if daw2 < 10:
        print(f"[!] ALERTA: Faltan alumnos en DAW2 (Actual: {daw2} / Mínimo: 10).")

# FUNCIONES PROFESOR
def alta_profesor(datos):
    """Registro un nuevo profesor introduciendo sus datos personales, creo un id y un email corporativo"""
    # Pido los datos del profesor
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    telefono = input("Teléfono: ")
    email_personal = input("Correo personal: ")


    # Para crear el id obtengo la lista de profesores, y le asigno el prefijo PROF1
    profesores = datos["Profesores"]
    prefijo = "PROF1"
    

    # Creo una lista vacia, recorro los profesores, compruebo si tienen el prefijo y obtengo el numero que tienen a partir de la quinta posicion([4:]), y lo añado a numeros.
    numeros = []
    for profesor in profesores:
        if profesor["id_persona"].startswith(prefijo):
            numeros.append(int(profesor["id_persona"][4:]))

    # Si la longitud de numeros es mayor a 0, cogo el numero mayor y le sumo 1; y si no es mayor a 0 creo uno (el 01) a partir de la quinta posicion.
    if len(numeros) > 0:
        nuevo_numero = max(numeros) + 1
    else:
        nuevo_numero = int(prefijo[4:] + "01")
    # Creo el id a partir de prof y del numero nuevo
    id_persona = "PROF" + str(nuevo_numero)

    # Creo el correo corporativo a partir de la primera letra del nombre, el primer apellido y g.educaand.es
    apellido1, apellido2 = apellidos.split(maxsplit=1)
    email_corporativo = nombre[:1].lower() + apellido1.lower() + "@g.educaand.es"

    # Una vez hecho esto, creo un diccionario con los datos del profesor nuevo, y lo añado a profesores
    nuevo_profesor = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": str(date.today()),
        "fecha_salida": "",
        "curso_academico": "2025-2026",
        "asignaturas_impartidas": ""
    }
    datos["Profesores"].append(nuevo_profesor)


    # Hago prints para comprobar que el registro ha funcionado.
    print("El profesor se ha registrado correctamente")
    print(f"ID del profesor registrado: {id_persona}")
    print(f"Email_corporativo: {email_corporativo}")

def baja_profesor(datos):
    id_profesor = input("Introduzca el id del profesor que quieres dar de baja: ").upper()
    #Creo esta variable para saber si exixte la id
    existe = False
    # Compruebo si coincide el id, y si coincide, que el profesor no tenga fecha de salida
    for profesor in datos["Profesores"]:
        if profesor["id_persona"] == id_profesor:
            existe = True
            print(f"Profesor: {profesor['nombre']} {profesor['apellidos']}")
            if profesor["fecha_salida"]:
                print("El profesor ya está dado de baja.")
            #Si el profesor no tiene fecha de salida, le añado la fecha actual a la fecha de salida. 
            else:
                profesor["fecha_salida"] = str(date.today())
                print(f"El profesor {profesor['nombre']} {profesor['apellidos']} se ha dado de baja correctamente.")
                print(f"Fecha de salida del profesor: {profesor['fecha_salida']}.")
            

    if existe == False:
        print("Ese id no corresponde a ningun profesor.")

# FUNCIONES CONSERJE
def alta_conserje(datos):
    """Registro un nuevo profesor introduciendo sus datos personales, creo un id y un email corporativo"""
    # Pido los datos del profesor
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    telefono = input("Teléfono: ")
    email_personal = input("Correo personal: ")


    # Para crear el id obtengo la lista de profesores, y le asigno el prefijo PROF1
    conserjeria = datos["Conserjeria"]
    prefijo = "CNS0"
    

    # Creo una lista vacia, recorro los profesores, compruebo si tienen el prefijo y obtengo el numero que tienen a partir de la cuarta posicion([3:]), y lo añado a numeros.
    numeros = []
    for conserje in conserjeria:
        if conserje["id_persona"].startswith(prefijo):
            numeros.append(int(conserje["id_persona"][3:]))

    # Si la longitud de numeros es mayor a 0, cogo el numero mayor y le sumo 1; y si no es mayor a 0 creo uno (el 01) a partir de la quinta posicion.
    if len(numeros) > 0:
        nuevo_numero = max(numeros) + 1
    else:
        nuevo_numero = int(prefijo[3:] + "01")
    # Creo el id a partir de prof y del numero nuevo
    id_persona = "CNS" + str(nuevo_numero)
    # Pregunto por el turno que desee
    turno = input("Turno (Mañana o Tarde): ").capitalize()
    while turno not in ["Mañana", "Tarde"]:
        print("Turno no valido.")
        turno = input("Turno (Mañana o Tarde): ").capitalize()
        
    # Una vez hecho esto, creo un diccionario con los datos del profesor nuevo, y lo añado a profesores
    nuevo_conserje = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": "",
        "email_personal": email_personal,
        "fecha_ingreso": str(date.today()),
        "fecha_salida": "",
        "turno": turno
    }
    datos["Conserjeria"].append(nuevo_conserje)


    # Hago prints para comprobar que el registro ha funcionado.
    print("El conserje se ha registrado correctamente")
    print(f"ID del conserje registrado: {id_persona}")

def baja_conserje(datos):
    id_conserje = input("Introduzca el id del conserje que quieres dar de baja: ").upper()
    #Creo esta variable para saber si exixte la id
    existe = False
    # Compruebo si coincide el id, y si coincide, que el profesor no tenga fecha de salida
    for conserje in datos["Conserjeria"]:
        if conserje["id_persona"] == id_conserje:
            existe = True
            print(f"Conserje: {conserje['nombre']} {conserje['apellidos']}")
            if conserje["fecha_salida"]:
                print("El conserje ya está dado de baja.")
            #Si el profesor no tiene fecha de salida, le añado la fecha actual a la fecha de salida. 
            else:
                conserje["fecha_salida"] = str(date.today())
                print(f"El conserje {conserje['nombre']} {conserje['apellidos']} se ha dado de baja correctamente.")
                print(f"Fecha de salida del conserje: {conserje['fecha_salida']}.")
            

    if existe == False:
        print("Ese id no corresponde a ningun conserje.")

# FUNCIONES LIMPIEZA
def alta_limpieza(datos):
    """Registro un nuevo profesor introduciendo sus datos personales, creo un id y un email corporativo"""
    # Pido los datos del profesor
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    telefono = input("Teléfono: ")
    email_personal = input("Correo personal: ")


    # Para crear el id obtengo la lista de profesores, y le asigno el prefijo PROF1
    limpieza = datos["Limpieza"]
    prefijo = "LMP0"
    

    # Creo una lista vacia, recorro los profesores, compruebo si tienen el prefijo y obtengo el numero que tienen a partir de la cuarta posicion([3:]), y lo añado a numeros.
    numeros = []
    for limpiador in limpieza:
        if limpiador["id_persona"].startswith(prefijo):
            numeros.append(int(limpiador["id_persona"][3:]))

    # Si la longitud de numeros es mayor a 0, cogo el numero mayor y le sumo 1; y si no es mayor a 0 creo uno (el 01) a partir de la quinta posicion.
    if len(numeros) > 0:
        nuevo_numero = max(numeros) + 1
    else:
        nuevo_numero = int(prefijo[3:] + "01")
    # Creo el id a partir de prof y del numero nuevo
    id_persona = "LMP" + str(nuevo_numero)
    # Pregunto por el turno que desee
    turno = input("Turno (Mañana o Tarde): ").capitalize()
    while turno not in ["Mañana", "Tarde"]:
        print("Turno no valido.")
        turno = input("Turno (Mañana o Tarde): ").capitalize()
    # Pregunto por la zona donde deseea ser asignado
    zona = input("Zona (Planta Baja, Planta 1 o Planta 2): ").capitalize()
    while zona not in ["Planta Baja", "Planta 1", "Planta 2"]:
        print("Planta no valida.")
        zona = input("Zona (Planta Baja, Planta 1 o Planta 2): ").capitalize()
        
    # Una vez hecho esto, creo un diccionario con los datos del profesor nuevo, y lo añado a profesores
    nuevo_limpiador = {
        "id_persona": id_persona,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": "",
        "email_personal": email_personal,
        "fecha_ingreso": str(date.today()),
        "fecha_salida": "",
        "turno": turno,
        "zona_asignada": zona
    }
    datos["Limpieza"].append(nuevo_limpiador)


    # Hago prints para comprobar que el registro ha funcionado.
    print("El limpiador se ha registrado correctamente")
    print(f"ID del limpiador registrado: {id_persona}")

def baja_limpiador(datos):
    id_limpiador = input("Introduzca el id del limpiador que quieres dar de baja: ").upper()
    #Creo esta variable para saber si exixte la id
    existe = False
    # Compruebo si coincide el id, y si coincide, que el profesor no tenga fecha de salida
    for limpiador in datos["Limpieza"]:
        if limpiador["id_persona"] == id_limpiador:
            existe = True
            print(f"Limpiador: {limpiador['nombre']} {limpiador['apellidos']}")
            if limpiador["fecha_salida"]:
                print("El limpiador ya está dado de baja.")
            #Si el profesor no tiene fecha de salida, le añado la fecha actual a la fecha de salida. 
            else:
                limpiador["fecha_salida"] = str(date.today())
                print(f"El limpiador {limpiador['nombre']} {limpiador['apellidos']} se ha dado de baja correctamente.")
                print(f"Fecha de salida del limpiador: {limpiador['fecha_salida']}.")
            

    if existe == False:
        print("Ese id no corresponde a ningun limpiador.")

# Recorro el excel
print(os.path.exists(nombre_archivo))
excel = pd.ExcelFile(nombre_archivo)
# recorro las hojas
for nombre_hoja in excel.sheet_names:

    df = pd.read_excel(excel, sheet_name=nombre_hoja)

# En los campos vacíos pongo none con df.where(pd.notna(df), None). No pongo df = df.fillna(“”) porque solo sirve para valores string en blanco.
    df = df.astype(object).where(pd.notna(df), None)

    # recorro las columnas de cada hoja, y muestro los valores de cada columna.
    print(f"=== HOJA: {nombre_hoja} ===")
    datos[nombre_hoja] = df.to_dict(orient="records")
    for dicc_persona in datos[nombre_hoja]:
        if nombre_hoja == "Alumnos":
            # Compruebo si son validos los correos
            correo = dicc_persona["email_corporativo"]
            if validar_correo(correo):
                print(f"{dicc_persona["nombre"]} dispone de email corporativo")
# Para imprimir el menu:
opcion = 0
while opcion != 15:
    print("==============================================")
    print(" SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW ")
    print("==============================================")
    
    print("[!] ALERTAS Y ESTADO DEL CENTRO:")
    alerta_alumnos(datos)
    
    print("==============================================")
    print("1. Alta de Alumno")
    print("2. Alta de Profesor")
    print("3. Alta de Conserje")
    print("4. Alta de Personal de Limpieza")
    print("5. Baja de Alumno")
    print("6. Baja de Profesor")
    print("7. Baja de Conserje")
    print("8. Baja de Personal de Limpieza")
    print("15. Guardar Cambios y Salir")
    print("==============================================")
    
    opcion = int(input("Seleccione una opción: "))
    match opcion:
        case 1:
            alta_alumno(datos)
        case 2:
            alta_profesor(datos)
        case 3:
            alta_conserje(datos)
        case 4:
            alta_limpieza(datos)
        case 5:
            baja_alumno(datos)
        case 6:
            baja_profesor(datos)
        case 7:
            baja_conserje(datos)
        case 8:
            baja_limpiador(datos)
        case 15:
            with pd.ExcelWriter(nombre_archivo, engine="openpyxl", mode="w") as xls:
                for nombre_hoja in datos:
                    df = pd.DataFrame(datos[nombre_hoja])
                    df.to_excel(xls, sheet_name=nombre_hoja, index=False)

            print("Datos guardados correctamente.")
            print("Saliendo del programa...")

        case _:
            print("Opción no válida o todavía no disponible.")