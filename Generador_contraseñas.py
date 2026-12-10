import secrets
import string

# 1. MOSTRAR EL TITULO DEL PROGRAMA

def mostrar_titulo():
    print("\n------------------------------")
    print(" GENERADOR DE CONTRASEÑAS")
    print("------------------------------")


# 2. SOLICITAR LA LONGITUD QUE TENDRÁ LA CONTRASEÑA

def solicitar_longitud():

    while True:
        try:
            longitud = int(input("\nIngrese la longitud (8-64) para crear su contraseña: "))

            if 8 <= longitud <= 64:
                return longitud
            else:
                print("La longitud debe estar entre 8 y 64.")

        except ValueError:
            print("Error: debe ingresar un número entero.")


# 3. SELECCIONAR LOS CARACTERES QUE TENDRÁ LA CONTRASEÑA

def seleccionar_confirmacion_caracteres(mensaje):
    while True:
        respuesta = input(mensaje).lower().strip()

        if respuesta == "s" or respuesta == "n":
            return respuesta

        print ("Respuesta no válida. Ingrese S o N para seleccionar al menos un caracter")

# 4. SELECCIONAR LOS TIPOS DE CARACTERES QUE QUIERE EN SU CONTRASEÑA

def seleccionar_caracteres():
    # TUPLA: almacena los nombres de los tipos de caracteres
    opciones = (
        "Minúsculas",
        "Mayúsculas",
        "Números",
        "símbolos"
    )
    # TUPLA: almacena las preguntas para el usuario
    preguntas = (
        "¿Incluir mayúsculas? (s/n): ",
        "¿Incluir minúsculas? (s/n): ",
        "¿Incluir números? (s/n): ",
        "¿Incluir símbolos? (s/n): "
    )
    #DICCIONARIO: relaciona cada tipo con sus caracteres
    caracteres_disponibles = {
        "mayusculas": string.ascii_uppercase,
        "minusculas": string.ascii_lowercase,
        "numeros": string.digits,
        "simbolos": string.punctuation
    }
