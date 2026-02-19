#json para leer y escribir el archivo JSON
import json
#importar path para verificar si el archivo existe 
# y mantener rutas de forma profesional
from pathlib import Path

#base dir para mantener la ruta del archivo data. json 
#de forma profesional y evitar problemasde rutas relativas
#el parent es el directorio de la carpeta actual, es decir, 
# inventory-system
BASE_DIR = Path(__file__).parent
#Data file es la ruta completa del archivo json,
# se construye a partir de la base dir y el nombre del archivo
DATA_FILE=BASE_DIR / "data.json"

#estructura base del sistema
BASE_ESTRUCTURE ={
    "productos":{},
    "ventas":[]
}
#esto se hace para que tenga una estructura simple y facil
#de agregar otras categorias en el futuro, como clientes, proveedores, etc.

#funcion para verificar el archivo data.json exista
#data_file.exists() verifica si el arhivo existe
#json.load(file) intenta leerlo si el json esta corrupto
# se lanza un error
#except json.JSONDecodeError captura el error de json corrupto
#with_suffix(".backup.json") 
# crea una ruta para el archivo de respaldo
#.rename(respaldo) 
# renombra el archivo corrupto a data.backup.json
def inicializar_datos():
    """
    Verifica si el archivo data.json existe,
    si no existe, lo crea con una estructura base.
    """
    #si el archivo no existe, se crea con la esstructura base
    if not DATA_FILE.exists():
        guardar_datos(BASE_ESTRUCTURE)
        return
    #si el archivo existe, se intenta cargar para verificar
    #que no esta corrupto, si si se renombra el archivo 
    # corrupto a data.backup.json y 
    # se crea uno nuevo con la estructura base para evitar perder datos importantes
    #con el except se captura cualquier error que pueda ocurrir al intentar cargar el archivo,
    # como un error de lectura o un error de permisos, y se maneja de la misma manera que 
    # un error de JSON corrupto, renombrando el archivo y 
    # creando uno nuevo con la estructura base para asegurar 
    # que el sistema pueda seguir funcionando sin problemas.
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            json.load(file)
    except (json.JSONDecodeError,Exception):
        respaldo=DATA_FILE.with_suffix(".backup.json")
        DATA_FILE.rename(respaldo)
        guardar_datos(BASE_ESTRUCTURE)
        
#con guardar_datos se guarda la estructura base en el archivo
# con open se abre el archivo de modo lectura,
# la w es para escribir, la r es para leer, y el encoding es para evitar problemas con caracteres especiales
#json.dump(datos, file, indent=4) escribe los datos en el archivo con una indentacion de 4 espacios para que sea legible
def guardar_datos(datos):
    """
    Guarda los datos proporcionados en el archivo data.json.
    """
    with DATA_FILE.open("w", encoding= "utf-8") as file:
        json.dump(datos, file, indent=4)

#en cargar_datos se abre el archivo en modo lectura 
#  se lee el contenido del arcivo y se devuelve 
# como un diccionario de python, json.load(file) 
# convierte el contenido del archivo JSON en un 
# diccionario de Python para que pueda ser utilizado 
# en el programa
def cargar_datos():
    """
    Carga los datos del archivo data.json y los devuelve como un diccionario.
    """
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
