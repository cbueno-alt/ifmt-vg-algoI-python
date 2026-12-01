# Desafio M01 · Calculadora de terminal
# Enunciado: aulas/M01_fundamentos/desafio/apostila.md no material do curso
def calculadora():
    print("Calculadora")
    print("Operações: +, -, *, /")

    while True:
        try:
            numero1 = float(input("Digite o primeiro número: "))
            operacao = input("Digite a operação (+, -, *, /): ").strip()
            numero2 = float(input("Digite o segundo número: "))

            if operacao == "+":
                resultado = numero1 + numero2
            elif operacao == "-":
                resultado = numero1 - numero2
            elif operacao == "*":
                resultado = numero1 * numero2
            elif operacao == "/":
                if numero2 == 0:
                    print("Erro: divisão por zero não é permitida.")
                    continue
                resultado = numero1 / numero2
            else:
                print("Operação inválida.")
                continue

            print(f"Resultado: {resultado}")

        except ValueError:
            print("Erro: digite apenas números válidos.")

        if input("Calcular novamente? (s/n): ").strip().lower() != "s":
            break


if __name__ == "__main__":
    calculadora()
