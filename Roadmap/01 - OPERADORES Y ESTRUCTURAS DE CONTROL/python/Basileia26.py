"""
Autora: Basileia26
Lenguaje: Python
"""
a = 5
b = 9

#Suma

suma = a + b
print(suma)
print(f"La suma de a+b es: {a+b}")

#Resta

resta = a - b 
print(resta)

#Multiplicación

multiplicacion = a * b

#División con decimales

division = a / b
print(division)

#División entera, da la parte entera solo

div = b / a
print(div)

#Módulo o resto de la divisón

modulo = b % a
print(modulo)

#potencia

potencia = a ** b
print(potencia)

#Comparación

comparacion = a >= b
print(comparacion)

#AND &&

y = suma == 14 and resta == -4
print(y)

#OR ||

o = suma == 14 or resta == 3
print(o)

#NOT !

negacion = not suma ==12
print(negacion)

#asignación

asignar = suma
print(asignar)

#asginacion y suma

asignar += 1
print (asignar)

#asignacion y resta

asignar -=2
print (asignar)

#asignación y multiplicación

asignar *=2
print (asignar)

#asignación y división

asignar /=2
print (asignar)

#asignación y módulo

asignar %=3
print (asignar)

#asignación y exponente

asignar **=2
print (asignar)

#asignación y división entera

asignar //=2
print (asignar)

#Identidad

identidad = asignar
op = identidad is asignar 
opo = identidad is not asignar
print (op)
print (opo)

#Pertenencia

letra = "casa"
resultado = 'a' in 'casa'
print(resultado)

#Operadores de bits

c = 10 #1010
d = 3 #0011
print(f"AND: 10 & 3 = {10 & 3}") #0010
print(f"OR: 10 | 3 = {10 | 3}") #1011
print(f"XOR: 10 ^ 3 = {10 ^ 3}") #1001
print(f"NOT: ~10 = {~10}") 
print(f"Desplazamiento a la derecha : 10 >> 2= {10 >> 2}") #0010
print(f"Desplazamiento a la izquierda : 10 << 2= {10 << 2}\n") #10100

#Estructuras de control

#if, elif, else (Condicional)

nota = 8
if nota >= 9:
    print("Sobresaliente")
elif nota >=5:
    print("Aprobado")
else:
    print("Suspenso")

#match, case

opcion = 2
match opcion:
    case 1:
        print("Iniciar")
    case 2:
        print("Configuración")
    case _:
        print("Opción no valida")

#for

for numero in range(3): #Imprime 0, 1 y 2
    print(numero)

#While 

contador = 0
while contador < 4:
    print(contador)
    contador +=1

#Manejo de excepciones
try:
    print(10/0)
except:
    print("Se ha producido un error")
finally:
    print("Ha finalizado el manejo de excepciones")

"""
Imprime los números del 10 al 55 ambos inclusivos que sean pares pero no múltiplos de 3
"""
for numero in range (10,56):
    if numero % 2 == 0 and numero != 16 and numero % 3 != 0:
        print (numero)
