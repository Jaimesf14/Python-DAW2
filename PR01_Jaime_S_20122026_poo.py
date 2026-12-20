from abc import ABC, abstractmethod
from datetime import date
import pandas as pd
class Persona(ABC):
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida):
        self.id_persona = id_persona
        self.nombre = nombre
        self.apellidos = apellidos
        self.telefono = telefono
        self.email_corporativo = email_corporativo
        self.email_personal = email_personal
        self.fecha_ingreso = fecha_ingreso
        self.fecha_salida = fecha_salida
    @property
    def nombre_completo(self):
        """Devuelve el nombre completo de la persona"""
        return f"{self.nombre} {self.apellidos}"
    
    def es_activo(self):
        """Devuelve True, si la persona no contiene fecha de salida"""
        return self.fecha_salida is None

    def dar_de_baja(self):
        """Asigno la fecha de salida al dia actual"""
        self.fecha_salida = date.today()

    @abstractmethod
    def to_dict(self):
        """Combierte los atributos en diccionario"""
        return{
            "id": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida
        }

class Alumno(Persona):
    def __init__(self, id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida, grupo_actual, curso_academico):
        super().__init__(id_persona, nombre, apellidos, telefono, email_corporativo, email_personal, fecha_ingreso, fecha_salida)
        self.grupo_actual = grupo_actual
        self.curso_academico = curso_academico

    def to_dict(self):
        """Combierte los atributos en diccionario"""
        return{
            "id_persona": self.id_persona,
            "nombre": self.nombre,
            "apellidos": self.apellidos,
            "telefono": self.telefono,
            "email_corporativo": self.email_corporativo,
            "email_personal": self.email_personal,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_salida": self.fecha_salida,
            "grupo_actual": self.grupo_actual,
            "curso_academico": self.curso_academico
        }
class Asignatura:
    def __init__(self, id_asignatura, nombre, grupo, id_profesor_asignado):
        self.id_asignatura = id_asignatura
        self.nombre = nombre
        self.grupo = grupo
        self.id_profesor_asignado = id_profesor_asignado
    def to_dict(self):
        return{
            "id_asignatura": self.id_asignatura,
            "nombre": self.nombre,
            "grupo": self.grupo,
            "id_profesor_asignado": self.id_profesor_asignado
        }
    
class Nota:
    def __init__(self, curso_academico, id_alumno, grupo, id_asignatura, trimestre_1, trimestre_2, evaluacion_final_1, evaluacion_final_2):
        self.curso_academico = curso_academico
        self.id_alumno = id_alumno
        self.grupo = grupo
        self.id_asignatura = id_asignatura
        self.trimestre_1 = trimestre_1
        self.trimestre_2 = trimestre_2
        self.evaluacion_final_1 = evaluacion_final_1
        self.evaluacion_final_2 = evaluacion_final_2
    def to_dict(self):
        """Combierte los atributos en diccionario"""
        return{
            "curso_academico": self.curso_academico,
            "id_alumno": self.id_alumno,
            "grupo": self.grupo,
            "id_asignatura": self.id_asignatura,
            "trimestre_1": self.trimestre_1,
            "trimestre_2": self.trimestre_2,
            "evaluacion_final_1": self.evaluacion_final_1,
            "evaluacion_final_2": self.evaluacion_final_2
        }
class GestorInstituto:
    def __init__(self, file_path):
        self.file_path = file_path
        self.alumnos = []
        self.notas = []
        self.asignaturas = []
    def cargar_datos(self):
        excel = pd.ExcelFile(self.file_path)
        for nombre_hoja in excel.sheet_names:
            df = pd.read_excel(self.file_path, sheet_name=nombre_hoja)
            df = df.astype(object).where(pd.notna(df), None)
            datos = df.to_dict(orient="records")
            if nombre_hoja == "Alumnos":
                for alumno in datos:
                    nuevo_alumno = Alumno(
                        alumno["id_persona"],
                        alumno["nombre"],
                        alumno["apellidos"],
                        alumno["telefono"],
                        alumno["email_corporativo"],
                        alumno["email_personal"],
                        alumno["fecha_ingreso"],
                        alumno["fecha_salida"],
                        alumno["grupo_actual"],
                        alumno["curso_academico"]    
                    )
                    self.alumnos.append(nuevo_alumno)
            if nombre_hoja == "Asignaturas":
                for asignatura in datos:
                    nueva_asignatura = Asignatura(
                        asignatura["id_asignatura"],
                        asignatura["nombre"],
                        asignatura["grupo"],
                        asignatura["id_profesor_asignado"]
                    )
                    self.asignaturas.append(nueva_asignatura)
            if nombre_hoja == "Notas":
                for nota in datos:
                    nueva_nota = Nota(
                        nota["curso_academico"],
                        nota["id_alumno"],
                        nota["grupo"],
                        nota["id_asignatura"],
                        nota["trimestre_1"],
                        nota["trimestre_2"],
                        nota["evaluacion_final_1"],
                        nota["evaluacion_final_2"]
                    )
                    self.notas.append(nueva_nota)

    def alta_alumno(self):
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
        alumnos = self.alumnos
        if grupo == "DAW1":
            prefijo = "ALU1"
        else:
            prefijo = "ALU2"

        # Creo una lista vacia, recorro los alumnos, compruebo si tiernen el prefijo y obtengo el numero que tienen a partir de la cuarta posicion([3:]), y lo añado a numeros.
        numeros = []
        for alumno in alumnos:
            if alumno.id_persona.startswith(prefijo):
                numeros.append(int(alumno.id_persona[3:]))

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
        nuevo_alumno = Alumno(
            id_persona,
            nombre,
            apellidos,
            telefono,
            email_corporativo,
            email_personal,
            str(date.today()),
            None,
            grupo,
            "2025-2026"
        )
        self.alumnos.append(nuevo_alumno)

        # Recorro las asignaturas para buscar las asignaturas especificas de cada grupo
        for asignatura in self.asignaturas:
            if asignatura.grupo == grupo:
                # Una vez encontradas las asignaturas añado el los datos requeridos a la hoja de notas(id_alumno, id_asignatura, grupo...)
                nueva_nota = Nota(
                    "2025-2026",
                    id_persona,
                    grupo,
                    asignatura.id_asignatura,
                    None,
                    None,
                    None,
                    None
                )
                self.notas.append(nueva_nota)
        # Hago prints para comprobar que el registro ha funcionado.
        print("El alumno se ha registrado correctamente")
        print(f"ID del alumno registrado: {id_persona}")
        print(f"Grupo: {grupo}")
        print(f"Email_corporativo: {email_corporativo}")

    def baja_alumno(self):
        id_alumno = input("Introduzca el id del alumno que quieres dar de baja: ").upper()

        # Creo esta variable para saber si existe el id
        existe = False

        # Compruebo si coincide el id y si el alumno no tiene fecha de salida
        for alumno in self.alumnos:
            if alumno.id_persona == id_alumno:
                existe = True
                print(f"Alumno: {alumno.nombre} {alumno.apellidos}")

                if not alumno.es_activo():
                    print("El alumno ya está dado de baja.")

                # Si el alumno está activo, le asigno la fecha actual
                else:
                    alumno.dar_de_baja()
                    print(f"El alumno {alumno.nombre} {alumno.apellidos} se ha dado de baja correctamente.")
                    print(f"Fecha de salida del alumno: {alumno.fecha_salida}.")

        if existe == False:
            print("Ese id no corresponde a ningún alumno.")


    def guardar_datos(self):
        """Guardo los datos de alumnos, asignaturas y notas en Excel"""
        with pd.ExcelWriter(
            self.file_path,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            # Alumnos
            datos = []
            for alumno in self.alumnos:
                datos.append(alumno.to_dict())
            df_guardar = pd.DataFrame(datos)
            df_guardar.to_excel(writer, sheet_name="Alumnos", index=False)

            # Asignaturas
            datos = []
            for asignatura in self.asignaturas:
                datos.append(asignatura.to_dict())
            df_guardar = pd.DataFrame(datos)
            df_guardar.to_excel(writer, sheet_name="Asignaturas", index=False)

            # Notas 
            datos = []
            for nota in self.notas:
                datos.append(nota.to_dict())
            df_guardar = pd.DataFrame(datos)
            df_guardar.to_excel(writer, sheet_name="Notas", index=False)

        print("Datos guardados correctamente.")

gestor = GestorInstituto("PR01 Datos.xlsx")
gestor.cargar_datos()
opcion = 0

while opcion != 15:

    print("==============================================")
    print(" SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW ")
    print("==============================================")

    print("[!] ALERTAS Y ESTADO DEL CENTRO:")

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
            gestor.alta_alumno()

        case 2:
            print("Sin hacer")

        case 3:
            print("Sin hacer")

        case 4:
            print("Sin hacer")

        case 5:
            gestor.baja_alumno()

        case 6:
            print("Sin hacer")

        case 7:
            print("Sin hacer")

        case 8:
            print("Sin hacer")

        case 15:
            gestor.guardar_datos()
            print("Saliendo del programa...")

        case _:
            print("Opción no válida o todavía no disponible.")

# Como continuaria:
# En las altas y bajas restantes y en las alertas, cogería la lógica de programacción estructurada, pero cambiaria los diccionarios por objetos como he hecho en el alta de alumno
# En cambiar turno, buscaría al conserje o personal de limpieza por su id y modificaría su atributo turno
# En cambiar zona asignada, buscaría al trabajador de limpieza por su id y modificaría su atributo zona
# En esignar profesor a asignatura buscaría la asignatura y el profesor correspondiente, y actualizaría el atributo id_profesor_asignado de la asignatura.
# En introducir o modificar nota individual buscaría el registro de notas del alumno y la asignatura correspondiente, y modificaría la nota del trimestre o evaluación seleccionada.
