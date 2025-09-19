lista_numeros =[]

num1 =int(input("digite um numero: "))
num2 =int(input("digite um numero: "))
num3 =int(input("digite um numero: "))
num4 =int(input("digite um numero: "))
num5 =int(input("digite um numero: "))
num6 =int(input("digite um numero: "))
num7 =int(input("digite um numero: "))
num8 =int(input("digite um numero: "))
num9 =int(input("digite um numero: "))
num10 =int(input("digite seu numero da chamada: "))

lista_numeros = [num1, num2, num3, num4, num5, num6, num7, num8, num9, num10]

ordem = sorted(lista_numeros)

repeticao = set(lista_numeros)

print(f"\n sua lista é {lista_numeros}")
print(f"\n sua lista em ordem crescente {ordem}")
print(f"\n sua lista sem repeticoes é {repeticao}")
