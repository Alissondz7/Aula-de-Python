import os


veiculo =input("digite o tipo de veiculo ")
print(os.system("cls"))
if veiculo != "moto" and veiculo != "carro" and veiculo != "caminhão":
    print (" escolha entre carro, moto ou caminhão ")
if veiculo == "moto":
    print (" valor é R$ 5 reais ")
elif veiculo == "carro":
    print (" valor é R$ 10 reais ")
elif veiculo == "caminhão":
    print ("valor é R$ 20 reais ")
    