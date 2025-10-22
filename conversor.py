tipo = input("C para centigrados o F para farenheit: ")

valor = input("ingresa el valor a convertir: ")

if tipo == "C":
    print(float(valor)*1.8+32)
elif tipo == "F":
    print((float(valor)-32)/1.8)
else:
    print("valor desconocido")