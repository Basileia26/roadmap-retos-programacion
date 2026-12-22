"""
Autora: Basileia26
Programa: Funciones
Fecha: 22/12/2026
"""

"""
Funciones definidas por el usuario
"""

# Simple

def greet():
    print("Hola, Python")

greet()

# Con retorno

def return_greet():
    return "Hola, Python"

greet = return_greet()
print(greet)

# Con un argumento

def arg_greet(name):
    print(f"Hola, {name}!")

arg_greet("Basileia26")

# Con argumentos

def arg_greet(greet, name):
    print(f"{greet}, {name}!")

arg_greet("Hi","Basi")

# Con un argumento predeterminado

def default_arg_greet(name ="Python"):
    print(f"Hola, {name}!")

default_arg_greet("Basi")
default_arg_greet()

# Con argumentos y retornos

def return_args_greet(great, name):
    return f"{great},{name}!"
print(return_args_greet("Hi", "Basi"))

# Con retorno de varios valores

def multiple_return_greet():
    return "Hola", "Python"

greet, name = multiple_return_greet()
print(greet)
print (name)
print(greet, name)

# Funciones con un número variable de argumentos

def variable_arg_greet(*name):
    for name in name:
        print(F"Hola, {name}!")

variable_arg_greet("Python", "Basi", "MoureDev", "comunidad")

# Con un número variable de argumentos con palabra clave

def variable_key_arg_greet(**names):
    for key, value in names.items():
        print(f"Hola, {value} ({key})!")

variable_key_arg_greet(
    language="Python", 
    name= "Basi", 
    alias="MoureDev", 
    age=36
    )
# Funciones dentro de funciones

def outer_function():
    def inner_function():
        print("Función interna: Hola, Python!")
    inner_function()

outer_function()

# Funciones del lenguaje(bulit-in)

print(len("Basieleia")) #Indica el número de caracteres

print(type("Basileia")) #Imprime el tipo de dato

print("Basileia".upper())

# Variables locales y globales

global_var ="Python"


def hello_python():
    local_var = "Hola" #variable local, solo funciona dentro de la función
    print(f"{local_var}, {global_var}!")

print(global_var)

hello_python()

"""
Ejercicio practico
"""

def listnumber(a, b)-> int:
    count = 0
    for number in range (1,101):
        if number % 3 ==0 and number % 5 == 0:
            print(a + " " + b)
        elif number % 3==0:
            print(a)
        elif number % 5 == 0:
            print (b)
        else:
            print(number)
            count += 1
    return count

print(listnumber("Fizz", "Buzz"))
