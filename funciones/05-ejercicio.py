def es_polindromo(texto):
    print(texto)
    print(texto[::-1])
    return texto == texto[::-1]


c=es_polindromo("reconocer")
print(c)

