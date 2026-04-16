a = float(input("digite p primeiro lado: "))
b = float(input("digite o segundo lado: "))
c = float(input("digite o terceiro lado: "))

if a + b <= c or a + c <= b or b + c <= a:
    print ("não é um triângulo")
elif a == b == c:
    print ("é um triângulo equilatero")
elif a != b != c:
    print ("é um triângulo escaleno")
else:
    print ("é um triangulo isósceles")