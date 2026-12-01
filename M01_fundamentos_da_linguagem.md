# Módulo 01 — Fundamentos da linguagem

**Nível:** Básico  
**Carga horária sugerida:** 12–16 h  
**Pré-requisitos:** Nenhum.

## Aulas

- **Aula 01.** Instalar Python, configurar VS Code, terminal e executar scripts
- **Aula 02.** Variáveis, atribuição, tipos (`int`, `float`, `str`, `bool`, `None`) e conversão
- **Aula 03.** Operadores aritméticos, relacionais e lógicos; precedência
- **Aula 04.** Entrada e saída, `print`, `input` e f-strings
- **Aula 05.** Condicionais `if`, `elif`, `else`
- **Aula 06.** Repetição `for`, `while`, `range`, `break`, `continue`
- **Aula 07.** Erros de sintaxe, execução e uso inicial do depurador

## Desafio 1 — Calculadora de terminal

> **Entrega:** `calculadora.py` e `README.md` na pasta `desafio_m01` do seu repositório no GitHub ([como entregar](modelo-aluno/COMO-ENTREGAR.md)).

### Enunciado

Escreva um programa de terminal que funcione como uma **calculadora com menu**.

Ao abrir, o programa mostra um menu com seis operações: **somar, subtrair, multiplicar, dividir, potência e resto**, e a opção **0 para sair**. A pessoa escolhe uma operação, digita dois números e vê o resultado com **duas casas decimais**. Depois de cada conta o menu aparece de novo, até a pessoa escolher sair.

O programa não pode quebrar nem aceitar o que não faz sentido:

- uma opção que não existe (por exemplo, `9`) mostra um aviso e volta ao menu **sem pedir os números**;
- divisão ou resto por zero mostra um aviso e volta ao menu.

Ao sair, o programa diz **quantas contas foram feitas**.

### Exemplo de funcionamento

O que aparece depois de `Opção:` e dos `:` foi digitado pela pessoa.

```
=== CALCULADORA PY ===

1-Somar 2-Subtrair 3-Multiplicar 4-Dividir 5-Potência 6-Resto 0-Sair
Opção: 1
Primeiro número: 8
Segundo número: 2
8.00 + 2.00 = 10.00

1-Somar 2-Subtrair 3-Multiplicar 4-Dividir 5-Potência 6-Resto 0-Sair
Opção: 9
Opção inválida. Escolha de 0 a 6.

1-Somar 2-Subtrair 3-Multiplicar 4-Dividir 5-Potência 6-Resto 0-Sair
Opção: 4
Primeiro número: 7
Segundo número: 0
Não dá para dividir por zero!

1-Somar 2-Subtrair 3-Multiplicar 4-Dividir 5-Potência 6-Resto 0-Sair
Opção: 0
Contas feitas: 1. Até a próxima!
```

Os textos e o visual podem ser do seu jeito. O **comportamento** tem que ser este.

### Requisitos

| # | O programa precisa… |
|---|---|
| R1 | oferecer as 6 operações: somar, subtrair, multiplicar, dividir, potência e resto |
| R2 | voltar ao menu depois de cada conta e só terminar com a opção `0` |
| R3 | avisar quando a opção não existe e voltar ao menu sem pedir números |
| R4 | avisar na divisão ou no resto por zero, sem quebrar |
| R5 | aceitar números com casas decimais (`8.5`) e mostrar o resultado com duas casas |
| R6 | mostrar, ao sair, quantas contas foram feitas |
| R7 | ter um `README.md` com: como rodar, o que o programa faz, uma limitação e **um bug que você encontrou** e como achou |

### Regras

- Use apenas variáveis, `input`, `print`, f-strings, operadores, `if/elif/else`, `while`, `for`, `break` e `continue`. Nada de `def`, listas ou `try`.
- Se a pessoa digitar texto no lugar de um número, o programa quebra com `ValueError`. **Neste desafio isso é aceitável**: registre no README como limitação.
- Pode pedir ajuda para entender um erro. Não pode copiar solução pronta (nem de colega, nem de IA).

### Dicas para começar

1. Faça o menu aparecer e ler a opção.
2. Coloque o menu dentro de um `while True:` e saia com `break` na opção `"0"`.
3. Faça **uma** operação funcionar do começo ao fim; depois acrescente as outras com `elif`.
4. Trate a opção inválida e a divisão por zero (`continue` volta ao começo do laço).
5. Conte as contas e mostre o total no final.

> `input()` sempre devolve texto: compare a opção com `"1"`, não com `1`.

### Teste antes de entregar

- [ ] `8` + `2` dá `10.00`
- [ ] `2` potência `10` dá `1024.00`
- [ ] `7` resto `3` dá `1.00`
- [ ] `7.5` dividido por `2` dá `3.75`
- [ ] opção `9` mostra o aviso e **não** pede números
- [ ] `7` dividido por `0` mostra o aviso e o menu volta
- [ ] a opção `0` encerra e mostra o total de contas

### Extras (opcionais)

- **Memória:** digitar `m` no lugar do primeiro número usa o resultado da última conta.
- **Três strikes:** 3 opções inválidas seguidas encerram o programa com uma mensagem.
- **Tabuada:** opção 7 pede um número e mostra a tabuada dele com `for`.
- **Média da turma:** opção 8 pergunta quantas notas são, lê todas e mostra a média.

### Avaliação

| Critério | Peso |
|---|---|
| R1 a R6 funcionam (lista de testes acima) | 6 |
| Código legível: nomes claros, indentação certa, sem repetição à toa | 2 |
| README completo, com o bug encontrado (R7) | 2 |
| Extras | até +1 |

> Este mesmo enunciado está em [aulas/M01_fundamentos/desafio/apostila.md](aulas/M01_fundamentos/desafio/apostila.md).

## Critérios para avançar

- [ ] Executa scripts de forma autônoma
- [ ] Resolve problemas com decisões e laços
- [ ] Consegue depurar erros básicos
