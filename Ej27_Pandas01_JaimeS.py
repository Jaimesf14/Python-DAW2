import os
import pandas as pd # pyright: ignore[reportMissingModuleSource] #pyignore
nombre_archivo="Ej 27 Pandas 1.xlsx"
nombre_hoja = "Alumnos"
datos = {}
print(os.path.exists(nombre_archivo))

# 3. Abrir el libro Excel con ExcelFile:
excel = pd.ExcelFile(nombre_archivo)

# 4.1. Utiliza pd.read_excel() pasando el objeto excel, el parámetro sheet_name=nombre_hoja y index_col=None (para que no use id_persona como índice). Guarda el resultado en df.
df = pd.read_excel(excel, sheet_name=nombre_hoja, index_col= None)

# 4.2. Rellena los datos vacios, con fillna() que es un método de la clase Dataframe que nos permite rellenar los valores nulos (NaN)
df = df.fillna("")

# 4.3. Ejecuta un print(df) para comprobar la tabla leída.
print(df)

# Guarda el resultado dentro de datos bajo la clave "Alumnos":datos[nombre_hoja] = df.to_dict(orient="records")
datos[nombre_hoja] = df.to_dict(orient="records")
for alumno in datos[nombre_hoja]:
    print(alumno)