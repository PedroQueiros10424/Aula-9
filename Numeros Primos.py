escolha = int(input("escolhe um número, para saber o seus divisores:" ))
numdiv=0
for x in range(1, escolha+1, 1):
    if escolha % x == 0:
        numdiv+=1
        print("O teu número é divisível por:", x )
if numdiv<=2:
    print("O teu número é primo")