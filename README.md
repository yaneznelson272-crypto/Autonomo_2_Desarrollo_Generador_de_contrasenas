# Autónomo_2_Desarrollo_Generador_de_contraseñas
**Aprendizaje Autónomo 2:** desarrollo del programa escogido 

**Descripción del proyecto:**

En el siguiente proyecto se desarrollara un programa en Python el cual permitirá desarrollar contraseñas seguras de manera sencilla mediante la selección de diferentes grupos de caracteres. 

El objetivo principal de este proyecto es facilitar la creación de contraseñas seguras que puedan ayudar a los usuarios a proteger sus cuentas e información personal de forma segura

**Objetivo general:** desarrollar un generador de contraseñas en Python que permita al usuario establecer una longitud entre 8 y 64 caracteres y seleccionar los tipos de caracteres que desea utilizar para generar una contraseña.

**Programas utilizados:**

**Python:** lenguaje de programación utilizado para desarrollar el proyecto.

**Módulo secrets:** permite seleccionar caracteres mediante funciones diseñadas para usos relacionados con la seguridad.

**Módulo string:** proporciona conjuntos de caracteres como letras, números y símbolos.

**GitHub:** plataforma utilizada para almacenar y documentar el código fuente del proyecto.

**Funcionalidades del programa**: 

    - Solicitar al usuario la longitud de la contraseña, estableciendo un rango de 8 a 64 caracteres.

    - Validar que la longitud ingresada sea un número entero.

    - Permitir seleccionar los grupos de caracteres: mayúsculas, minúsculas, números y símbolos.

    - Validar que las respuestas del usuario sean S o N.

    - Comprobar que se haya seleccionado al menos un grupo de caracteres.

    - Garantizar al menos un carácter de cada grupo seleccionado.

    - Generar una contraseña utilizando el módulo secrets.

    - Mezclar los caracteres de la contraseña generada.

    - Mostrar la contraseña generada en la consola.
    
**Funcionamiento del programa**: 

    - El programa se inicia desde el archivo Librerías.py.

    - Se importan las funciones del archivo Generador_contraseñas.py.

    - Se muestra el título del generador de contraseñas.

    - Se solicita la longitud de la contraseña.

    - Se comprueba que la longitud ingresada sea válida.

    - Se permite seleccionar los grupos de caracteres.

    - Se verifica que se haya seleccionado al menos un grupo.

    - Se genera la contraseña utilizando el módulo secrets.

    - Se mezclan los caracteres seleccionados.

    - Se muestra la contraseña generada al usuario.

**Otras herramientas utilizadas**

También utilizamos funciones y estructuras propias de Python:

    - **print():** muestra información en la consola.
  
    - **input():** permite recibir datos del usuario.
  
    - **int():** convierte la longitud ingresada en un número entero.
  
    - **lower():** convierte las respuestas del usuario a minúsculas.
  
    - **strip():** elimina espacios al inicio y al final de las respuestas.
  
    - **range():** permite generar una secuencia de números para recorrer las posiciones de las tuplas y listas.
  
    - **len():** permite conocer la cantidad de elementos de una lista, tupla u otra colección.
  
    - **while:** permite validar los datos y repetir solicitudes.
  
    - **for:** permite recorrer los elementos mediante índices.
  
    - **if / else:** permite evaluar condiciones.
  
    - **try / except:** permite controlar errores al ingresar la longitud.
  
    - **def:** permite crear funciones para organizar el código.
  
    - **return:** devuelve los resultados de las funciones.
  
    - **append():** agrega elementos a una lista.
  
    - **join():** une los caracteres de una lista en una cadena de texto.

**Estructuras de datos utilizadas:**

    - **Listas:** permiten almacenar los grupos de caracteres seleccionados y los caracteres de la contraseña.
  
    - **Tuplas:** almacenan los nombres de las opciones y las preguntas que se presentan al usuario.
  
    - **Diccionarios:** relacionan cada tipo de carácter con los caracteres correspondientes.
  
    - **Índices:** permiten acceder a los elementos de las listas y tuplas mediante sus posiciones.

**Otras operaciones:**

    - **secrets.choice():** selecciona caracteres de manera aleatoria y segura.

    - **secrets.SystemRandom().shuffle():** mezcla los caracteres de la contraseña.
    
**Organización de los archivos**

El proyecto está dividido en dos archivos para mantener el código organizado y facilitar su funcionamiento.

**Generador_contraseñas.py:** contiene las importaciones de los módulos secrets y string, además de las funciones encargadas de solicitar datos, validar respuestas, seleccionar caracteres, generar contraseñas y mostrar resultados.

**Librerías.py:** importa las funciones del archivo "Generador_contraseñas.py" y contiene el programa principal encargado de ejecutar las operaciones en el orden correspondiente.

Esta organización permite separar las funciones del programa de su ejecución principal.
