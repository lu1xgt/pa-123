paredeA = float(input("digite quatos metros quadrados tem a parede: "))

if paredeA % 54 == 0:
    latas = paredeA / 54
    preco = latas * 80

    print (f"você precissa comprar {latas} e ira pagar {preco} reais")
else:
    resto = paredeA % 54
    latas = (((paredeA - resto)/ 54)+1)
    preco = latas * 80

    print (f"você precissa comprar {latas} e ira pagar {preco} reais")
