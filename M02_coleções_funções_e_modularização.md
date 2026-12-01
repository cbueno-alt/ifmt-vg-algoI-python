# Módulo 02 — Coleções, funções e modularização

**Nível:** Básico  
**Carga horária sugerida:** 14–18 h  
**Pré-requisitos:** Módulo 01.

## Aulas

- **Aula 01.** Listas, tuplas, conjuntos e dicionários: escolha da estrutura
- **Aula 02.** Indexação, slicing, iteração e operações comuns
- **Aula 03.** Comprehensions e funções `enumerate`, `zip`, `sorted`
- **Aula 04.** Definição de funções, parâmetros, retorno e escopo
- **Aula 05.** Argumentos posicionais, nomeados, padrões, `*args` e `**kwargs`
- **Aula 06.** Módulos, pacotes, `import` e `if __name__ == "__main__"`
- **Aula 07.** Docstrings e organização de um projeto simples

## Desafio 2 — Gerenciador de contatos

> **Entrega:** `contatos.py`, `main.py` e `README.md` na pasta `desafio_m02` do seu repositório no GitHub ([como entregar](modelo-aluno/COMO-ENTREGAR.md)).

### Enunciado

Escreva uma **agenda de contatos de terminal**. Pelo menu, a pessoa pode **cadastrar, listar, buscar, editar e excluir** contatos.

Cada contato tem **nome**, **telefone** e **e-mail** (o e-mail é opcional). Os contatos ficam guardados na memória enquanto o programa está aberto e somem quando ele fecha.

Cada operação tem uma regra:

- **Cadastrar:** recusa nome vazio e nome repetido. `Bia` e `bia` são a mesma pessoa.
- **Listar:** mostra os contatos numerados e em ordem alfabética.
- **Buscar:** encontra por parte do nome. Buscar `bi` acha `Bia` e `Fabiana`.
- **Editar:** muda o telefone e/ou o e-mail. Apertar Enter sem digitar nada mantém o valor antigo.
- **Excluir:** remove pelo nome e avisa se o contato não existe.

O código deve ficar em **dois arquivos**:

- `contatos.py` tem **uma função para cada tarefa** (cadastrar, buscar, editar…), todas com docstring. Essas funções recebem dados e devolvem resultados: **nenhuma usa `input`**.
- `main.py` tem o menu, conversa com a pessoa e chama as funções de `contatos.py`.

Cada contato é um dicionário, e a agenda é uma lista desses dicionários:

```python
agenda = [
    {"nome": "Ana", "telefone": "98888-2222", "email": ""},
    {"nome": "Bia", "telefone": "99999-1111", "email": "bia@email.com"},
]
```

### Exemplo de funcionamento

```
=== AGENDA PY ===
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 1
Nome: Bia
Telefone: 99999-1111
E-mail (Enter pula): bia@email.com
Bia cadastrado(a)!
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 1
Nome: bia
Telefone: 1
E-mail (Enter pula):
Já existe um contato chamado bia.
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 3
Buscar por: bi
1. Bia | 99999-1111 | bia@email.com
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 0
Até mais! 1 contato(s) na agenda (e eles somem ao fechar).
```

### Requisitos

| # | O programa precisa… |
|---|---|
| R1 | guardar cada contato como dicionário (`nome`, `telefone`, `email`) numa lista |
| R2 | **cadastrar** sem aceitar nome vazio nem nome repetido (sem diferenciar maiúsculas) |
| R3 | **listar** numerado e em ordem alfabética |
| R4 | **buscar** por parte do nome |
| R5 | **editar** telefone e/ou e-mail, mantendo o valor antigo quando vier vazio |
| R6 | **excluir** pelo nome, avisando se o contato não existe |
| R7 | ter em `contatos.py` uma função por tarefa, com docstring e sem `input` |
| R8 | ter o menu em `main.py`, que faz `import contatos` e tem `main()` com `if __name__ == "__main__":` |
| R9 | ter um `README.md` com: como rodar, o que cada arquivo tem, o que o programa faz e uma limitação |

### Regras

- Nada de arquivos, `try` ou classes. Os contatos somem ao fechar; **isso é esperado**: registre no README como limitação.
- Pode pedir ajuda para entender um erro. Não pode copiar solução pronta (nem de colega, nem de IA).

### Dicas para começar

1. Em `contatos.py`, escreva `cadastrar(agenda, nome, telefone, email="")` e teste dentro de `if __name__ == "__main__":`.
2. Escreva `mostrar(lista)` para imprimir contatos.
3. Crie `main.py` com o menu e chame as duas funções.
4. Acrescente `buscar`, `editar` e `excluir`, uma de cada vez.

| Preciso de… | Use |
|---|---|
| comparar sem ligar para maiúsculas | `nome.lower()` |
| ver se um texto contém outro | `"bi" in "bia"` → `True` |
| filtrar uma lista | `[c for c in agenda if ...]` |
| ordenar dicionários pelo nome | `sorted(agenda, key=pegar_nome)` |
| numerar a listagem | `enumerate(..., start=1)` |
| editar só o que veio | `editar(agenda, "Ana", telefone="1234")` com `**kwargs` |

### Teste antes de entregar

- [ ] cadastrar `Bia` e depois `bia` → o segundo é recusado
- [ ] cadastrar com nome vazio → recusado
- [ ] cadastrar `Caio`, `Ana` e `Bia` e listar → Ana, Bia, Caio, numerados
- [ ] buscar `a` → acha os três; buscar `CA` → acha Caio; buscar `zé` → "nenhum"
- [ ] editar o telefone da Ana deixando o e-mail vazio → só o telefone muda
- [ ] excluir `bia` → some da lista; excluir `zé` → aviso
- [ ] `python contatos.py` roda os testes **sem** abrir o menu
- [ ] `print(contatos.cadastrar.__doc__)` mostra a docstring

### Extras (opcionais)

- **Mais campos:** aniversário ou Instagram, sem mudar o menu.
- **Favoritos:** marcar contatos com estrela e listar só eles.
- **Busca em tudo:** procurar também no telefone e no e-mail.
- **Estatística:** quantos contatos têm e-mail e quantos não têm.

### Avaliação

| Critério | Peso |
|---|---|
| R1 a R6 funcionam (lista de testes acima) | 5 |
| Organização: uma função por tarefa, sem `input` em `contatos.py`, sem código repetido (R7, R8) | 3 |
| Docstrings e README (R7, R9) | 2 |
| Extras | até +1 |

> Este mesmo enunciado está em [aulas/M02_colecoes_funcoes_modulos/desafio/apostila.md](aulas/M02_colecoes_funcoes_modulos/desafio/apostila.md).

## Critérios para avançar

- [ ] Escolhe coleções adequadas
- [ ] Evita duplicação com funções
- [ ] Importa e organiza módulos sem efeitos colaterais indesejados
