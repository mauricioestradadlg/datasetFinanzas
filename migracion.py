import pandas as pd
import openpyxl
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Date


def crearDatasetNuevo():
    excel = "evidenciaFinalEsquemas.xlsx"

    # Cada elemento es: (hoja, tabla)
    tablas = [
        ("FEMSA", "Table_1"),
        ("WALMEX", "Table_2"),
        ("GIGANTE", "Table_3"),
        ("IPC", "Table_4"),
        ("NYSE", "Table_5"),
        ("NASDAQ", "Tabla4"),
        ("IBEX", "Tabla5"),
    ]

    workbook = openpyxl.load_workbook(excel, data_only=True)
    columnas = []

    for hoja, tabla in tablas:
        worksheet = workbook[hoja]
        rango = worksheet.tables[tabla].ref
        filas = [[celda.value for celda in fila[:2]] for fila in worksheet[rango]][1:]
        df = pd.DataFrame(filas, columns=["Fecha", "Precio"]).dropna(subset=["Fecha"])

        fechas = pd.to_datetime(df["Fecha"], format="%d.%m.%Y")
        # IPC y NYSE traen los precios como texto ("21,713.10"): se quita la coma
        precios = pd.to_numeric(df["Precio"].astype(str).str.replace(",", ""), errors="coerce")

        # Serie con la fecha como índice y el nombre de la hoja como columna
        columnas.append(pd.Series(precios.values, index=fechas, name=f"{hoja} precios"))

    # concat une las 7 columnas por fecha; donde no hay precio queda vacío (NaN)
    dataset = pd.concat(columnas, axis=1, sort=True).sort_index()
    dataset.index.name = "Fecha"
    return dataset.reset_index()


dataset = crearDatasetNuevo()
#print(dataset.to_string(index=False, na_rep="null"))
#print(f"Total de fechas: {len(dataset)}")

# Guarda el dataset en un archivo CSV, con "null" en los vacíos
dataset.to_csv("dataset_precios.csv", index=False, na_rep="null", date_format="%d.%m.%Y")


def migrarANeon(dataset, nombre_tabla="datasetFinanzas"):
    load_dotenv()  # lee el archivo env de la carpeta
    url = os.getenv("DATABASE_URL")

    # Nombres sin espacios ni mayúsculas, ejemplo: "FEMSA precios" -> "femsa_precios"
    tabla = dataset.rename(columns=lambda c: c.lower().replace(" ", "_"))

    engine = create_engine(url)
    # begin() guarda los cambios al final, o los deshace si algo falla
    with engine.begin() as conexion:
        tabla.to_sql(nombre_tabla, conexion, if_exists="fail", index=False,
                     dtype={"fecha": Date()})

    print(f"Se cargaron {len(tabla)} filas en la tabla {nombre_tabla}")


#migrarANeon(dataset)