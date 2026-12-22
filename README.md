PROYECTO DE DASHBOARD FINANZAS:

De que consiste: este es un dashboard en Power BI (dashboardFinanzas.pbix) que hice a partir de un archivo excel que tenia de un proyecto final para una de mis clases de mi certificado de finanzas durante la carrera.


Hice una migracion de datos desde el Excel original (evidenciaFinalEsquemas.xlsx) hacia una base de datos POSGRESQL en Neon mediante un script de Python (migracion.py)

El archivo "scriptInicial.py" es basicamente para leer las tablas de cada hoja en el Excel y revisar cuantas fechas unicas habia en todos los datasets

El archivo "script.py" es para crear el nuevo dataset guardado en un CSV (dataset_precios.csv) en la cual se basaria la tabla nueva en la nube con SQL
