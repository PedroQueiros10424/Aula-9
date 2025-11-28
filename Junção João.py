b=4
a=int(input("Tenta adivinhar o número secreto de 1 a 5:"))
while a!=b:
    a = int(input("Tenta adivinhar o número secreto de 1 a 5:"))


print("Acertas-te, o teu número da sorte é:",b)
for x in range(b, 51, b):
    print(x)
print("Contagem Múltipla Concluída!")