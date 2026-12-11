# IMPORTAR LAS FUNCIONES DEL ARCHIVO Generador_contraseñas.py

from Generador_contraseñas import (
    mostrar_titulo,
    solicitar_longitud,
    seleccionar_caracteres,
    generar_contrasena,
    mostrar_resultado
)


# 1. PROGRAMA PRINCIPAL

def main():

    # Mostrar el titulo
    mostrar_titulo()

    # Solicitar la longitud
    longitud = solicitar_longitud()

    # Seleccionar los tipos de caracteres
    grupos = seleccionar_caracteres()

    # Generar la contraseña
    contrasena = generar_contrasena(longitud, grupos)

    # Mostrar la contraseña generada
    mostrar_resultado(contrasena)


# 2. INICIAR EL PROGRAMA

if __name__ == "__main__":
    main()