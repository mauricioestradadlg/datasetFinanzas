import pandas as pd
import openpyxl


def imprimirTablas():
    excel = "evidenciaFinalEsquemas.xlsx"

    # Se guardan los nombres de las hojas y tablas que se extraeran del excel
    # y los títulos para imprimir en consola dentro de una lista
    tablas = [
        ("FEMSA", "Table_1", "Precios Accion Femsa"),
        ("WALMEX", "Table_2", "Precios Accion Walmex"),
        ("GIGANTE", "Table_3", "Precios Accion Grupo Gigante"),
        ("IPC", "Table_4", "Precios Indice IPC"),
        ("NYSE", "Table_5", "Precios Indice NYSE"),
        ("NASDAQ", "Tabla4", "Precios Indice NASDAQ"),
        ("IBEX", "Tabla5", "Precios Indice IBEX"),
    ]

    # El archivo se carga una sola vez, fuera del ciclo
    workbook = openpyxl.load_workbook(excel, data_only=True)

    # En cada vuelta se procesa una hoja con su tabla
    for hoja, tabla, titulo in tablas:
        worksheet = workbook[hoja]
        rango = worksheet.tables[tabla].ref
        datos = [[celda.value for celda in fila[:2]] for fila in worksheet[rango]]
        df = pd.DataFrame(datos[1:], columns=datos[0])

        print("\n\n")
        print(f"{titulo}: ")
        print("_____________________________")
        print(df.head())
        print(df.tail())
        print("_____________________________")


def imprimirFechasUnicas():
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
    fechas = set()  # un set no admite repetidos

    for hoja, tabla in tablas:
        worksheet = workbook[hoja]
        rango = worksheet.tables[tabla].ref
        columna = [fila[0].value for fila in worksheet[rango]][1:]
        fechas.update(pd.to_datetime(pd.Series(columna).dropna(), format="%d.%m.%Y").dt.date)

    print("\nFechas unicas de todas las tablas:")
    for fecha in sorted(fechas):
        print(fecha.strftime("%d.%m.%Y"))
    print(f"Total: {len(fechas)}")

imprimirTablas()
#imprimirFechasUnicas()