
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

def seleccionar_caracteres():

    caracteres = ""

    print("\nSeleccione los tipos de caracteres:")

    mayusculas = input("¿Incluir mayúsculas? (s/n): ").lower()
    minusculas = input("¿Incluir minúsculas? (s/n): ").lower()
    numeros = input("¿Incluir números? (s/n): ").lower()
    simbolos = input("¿Incluir símbolos? (s/n): ").lower()

    if mayusculas == "s":
        caracteres += string.ascii_uppercase

    if minusculas == "s":
        caracteres += string.ascii_lowercase

    if numeros == "s":
        caracteres += string.digits

    if simbolos == "s":
        caracteres += string.punctuation

    return caracteres


# 4. GENERAR LA CONTRASEÑA

def generar_contrasena(longitud, caracteres):

    contrasena = ""

    for i in range(longitud):
        contrasena += secrets.choice(caracteres)

    return contrasena


# 5. PROGRAMA PRINCIPAL

def main():

    mostrar_titulo()

    longitud = solicitar_longitud()

    caracteres = seleccionar_caracteres()

    while caracteres == "":
        print("\nDebe seleccionar al menos un tipo de caracter.")
        caracteres = seleccionar_caracteres()

    contrasena = generar_contrasena(longitud, caracteres)

    print("\n------------------------------")
    print(" SU CONTRASEÑA GENERADA ES:")
    print("------------------------------")
    print(contrasena)


# 6. INICIAR EL PROGRAMA

if __name__ == "__main__":
    main()
