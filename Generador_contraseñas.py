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
        "Símbolos"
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
        "Mayúsculas": string.ascii_uppercase,
        "Minúsculas": string.ascii_lowercase,
        "Números": string.digits,
        "Símbolos": string.punctuation
    }
    #LISTA: alamacena a los grupos selecionados
    grupo = []

    print ("\nSeleccione los tipos de caracteres: ")

    for i in range(len(opciones)):

        tipo = opciones[i]
        pregunta = preguntas[i]

        respuesta = seleccionar_confirmacion_caracteres(pregunta)

        if respuesta == "s":
            grupo.append(caracteres_disponibles[tipo])


    #Comprobar que al menos se haya selecionado al menos un grupo de caracteres

    while len(grupo) == 0:
        print ("\nDebe seleccionar al menos un tipo de caracter.")
        for i in range(len(opciones)):
            respuesta = seleccionar_confirmacion_caracteres(preguntas[i])

            if respuesta == "s":
                grupo.append(caracteres_disponibles[opciones[i]])

    return grupo

# GENERAR LA CONTRASEÑA

def generar_contrasena(longitud, grupos):

    if len(grupos) == 0:
        raise ValueError("Debe seleccionar al menos un grupo.")

    # LISTA: almacena los caracteres de la contraseña
    contrasena = []

    # INDEX: recorrer los grupos seleccionados
    for i in range(len(grupos)):

        caracter = secrets.choice(grupos[i])
        contrasena.append(caracter)

    # Unir todos los caracteres disponibles
    todos_caracteres = "".join(grupos)

    # Completar la longitud solicitada
    while len(contrasena) < longitud:

        caracter = secrets.choice(todos_caracteres)
        contrasena.append(caracter)

    # Mezclar los caracteres de la contraseña
    secrets.SystemRandom().shuffle(contrasena)

    # Convertir la lista en una cadena de texto
    return "".join(contrasena)


# 6. MOSTRAR EL RESULTADO

def mostrar_resultado(contrasena):

    print("\n------------------------------")
    print("  SU CONTRASEÑA GENERADA ES:")
    print("------------------------------")
    print(contrasena)
    print("------------------------------")
