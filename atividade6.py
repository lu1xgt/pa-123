valorH = float(input("digite seu salario por hora: "))
horas = float(input("digite quantas horas você trabalha por mes: "))

salarioB = valorH * horas
ir = (salarioB / 100) * 11
inss = (salarioB / 100) * 8
sindicato = (salarioB / 100) * 5
descontos = ir + inss + sindicato
salarioL = salarioB - descontos

print (f"salario bruto: R$ {salarioB}")
print (f"IR(11%): R$ {ir}")
print (f"INSS(11%): R$ {inss}")
print (f"sinticato(11%): R$ {sindicato}")
print (f"salario liquido: R$ {salarioL}")