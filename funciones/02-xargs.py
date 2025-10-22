def sumar(a,b):
    print(a+b)

sumar(10,5)
#aqui empieza el xargs
def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print(resultado)

suma(5,5,5,5)
suma(100,1)
   
