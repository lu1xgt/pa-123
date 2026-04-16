peso = float(input("digite o peso do peixe: "))
multa = 0
exedente = 0

if peso > 50:
    exedente = peso - 50
    multa = exedente * 4
    print (f"o exedente é de: {exedente} kilos")
    print (f"a multa é de: {multa} reais")
else:
    print (f"O exedente é de: {exedente} kilos")
    print (f"A multa é de: {multa} reais")