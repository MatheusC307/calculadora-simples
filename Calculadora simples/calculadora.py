# Calculadora Simples em Python
print("Bem-vindo a Calculadora Simples!") 
numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

# Exibindo as opções de operações para o usuário!!
print("Escolha a operação:")
print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

operacao = input("Digite o número da operação desejada: ")

if operacao == '1':
    resultado = numero1 + numero2
    print(f"O resultado da adição é: {resultado}")
elif operacao == '2':
    resultado = numero1 - numero2
    print(f"O resultado da subtração é: {resultado}")
elif operacao == '3':
    resultado = numero1 * numero2
    print(f"O resultado da multiplicação é: {resultado}")
elif operacao == '4':
    if numero2 != 0: # Verificando se o divisor não é zero para evitar erro de divisão por zero
        resultado = numero1 / numero2
        print(f"O resultado da divisão é: {resultado}")
    else:
        print("Erro: Divisão por zero não é permitida!")
else:
    print("Opção inválida! Por favor, escolha uma operação válida.")