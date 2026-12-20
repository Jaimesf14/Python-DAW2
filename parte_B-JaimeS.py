from abc import ABC, abstractmethod
from datetime import date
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
            "id": self.id_persona,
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
