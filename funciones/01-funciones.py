print("hola mundo")
#sitaxis basica
def hola():
    print("Hola David")

hola()

#argumentos y parametros de una funcion
def saludar(nombre):
    print(f"Hola {nombre}")

saludar("Santiago")

#argumentos opcionales

def listar(nombre2, apellido="Posada"):
    print(f"Hola {nombre2} {apellido}")

listar("David", "Gil")


#argumentos nombrados
listar(apellido="Posada", nombre2="Diego")