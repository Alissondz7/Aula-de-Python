import random
palpite =float (input("digite um numero "))
numero= random.randint(1,10)
if palpite >10:
    print (" digite um numero entre 1 e 10")
    
if palpite== numero:
    print (" vc acertou ")
else :
    print (f"errou, o numero era {numero}")