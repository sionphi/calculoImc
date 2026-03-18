peso = float(input("Digite seu peso em KG: "))
altura = float(input("Digite sua altura em metros: "))
imc = peso / (altura ** 2)

if imc < 18.5:
    print("Abaixo do peso")
elif imc <= 24.9:
    print("Peso normal")
elif imc <= 29.9:
    print("Sobrepeso")
elif imc <= 39.9:
    print("Obesidade")
else:
    print("Obesidade grave")

print(f"Seu IMC é {imc:.2f}")