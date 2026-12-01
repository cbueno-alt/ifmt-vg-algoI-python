# Módulo 03 — Arquivos, exceções e biblioteca padrão

**Nível:** Básico sólido  
**Carga horária sugerida:** 12–16 h  
**Pré-requisitos:** Módulos 01–02.

## Aulas

- **Aula 01.** Leitura e escrita de arquivos com `pathlib` e `open`
- **Aula 02.** Context manager `with` para arquivos
- **Aula 03.** CSV e JSON com a biblioteca padrão
- **Aula 04.** Tratamento de exceções: `try`, `except`, `else`, `finally`, `raise`
- **Aula 05.** Exceções específicas e validação de dados
- **Aula 06.** Bibliotecas `datetime`, `collections`, `itertools`, `statistics`
- **Aula 07.** Noções de encoding, caminhos e portabilidade

## Desafio 3 — Agenda que não esquece: cadastro em JSON com backup

> **Entrega:** `main.py`, `contatos.py`, `armazenamento.py`, `entrada.py` e `README.md` na pasta `desafio_m03` do seu repositório no GitHub ([como entregar](modelo-aluno/COMO-ENTREGAR.md)).

### Enunciado

Parta da **sua agenda de contatos do Desafio 2** e faça três melhorias: ela passa a **guardar os contatos em arquivo**, a **se recuperar quando esse arquivo estraga** e a **não quebrar com entrada errada**.

O menu continua o mesmo (cadastrar, listar, buscar, editar, excluir). O que muda:

1. **Os contatos não somem mais.** Eles ficam em `dados/contatos.json`. Ao abrir, o programa carrega esse arquivo; se ele ainda não existe, começa com a agenda vazia e avisa.
2. **Tudo é salvo na hora.** Depois de cada cadastro, edição ou exclusão, a agenda é gravada no JSON.
3. **Sempre há um backup.** Antes de gravar, o `contatos.json` atual é copiado para `dados/contatos_backup.json`.
4. **Arquivo estragado não derruba o programa.** Se o `contatos.json` não puder ser lido, o programa avisa e recupera os contatos do backup. Se o backup também estiver estragado, começa vazio, com aviso.
5. **Entrada errada não derruba o programa.** Letra ou número fora do menu, nome ou telefone vazio e e-mail sem `@` fazem o programa avisar e **perguntar de novo**.

Em nenhum desses casos pode aparecer traceback na tela.

O código fica dividido em quatro arquivos:

| Arquivo | Responsabilidade |
|---|---|
| `contatos.py` | as funções do Desafio 2, **sem mudar** |
| `armazenamento.py` | `carregar()` e `salvar(agenda)`: JSON, backup e recuperação |
| `entrada.py` | leituras validadas (opção do menu, nome, telefone, e-mail) |
| `main.py` | o menu, juntando tudo |

### Exemplo de funcionamento

Primeira vez:

```
=== AGENDA PY ===
Nenhum contato salvo ainda. Começando com a agenda vazia.
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 1
Nome: Ana
Telefone: 98888-2222
E-mail (Enter pula): ana.email
E-mail inválido: falta o @.
E-mail (Enter pula): ana@email.com
Ana cadastrado(a)!
(salvo)
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: abc
Isso não é um número inteiro. Tente de novo.
Opção: 0
Até mais! 1 contato(s) guardado(s) em dados\contatos.json.
```

Abrindo de novo, a Ana continua lá:

```
=== AGENDA PY ===
1 contato(s) carregado(s) de dados\contatos.json.
1-Cadastrar 2-Listar 3-Buscar 4-Editar 5-Excluir 0-Sair
Opção: 2
1. Ana | 98888-2222 | ana@email.com
```

Com o `contatos.json` estragado:

```
=== AGENDA PY ===
Atenção: dados\contatos.json está estragado.
Recuperei 1 contato(s) do backup.
```

### Requisitos

| # | O programa precisa… |
|---|---|
| R1 | carregar `dados/contatos.json` ao iniciar; se não existir, começar vazio com aviso |
| R2 | gravar a agenda em JSON depois de **cada** alteração, com `with`, `encoding="utf-8"` e `ensure_ascii=False` |
| R3 | copiar o `contatos.json` atual (se estiver bom) para `contatos_backup.json` antes de gravar |
| R4 | recuperar do backup quando o `contatos.json` estiver estragado; sem backup bom, começar vazio com aviso |
| R5 | repetir a pergunta do menu até vir um inteiro de 0 a 5 |
| R6 | exigir nome e telefone; aceitar e-mail vazio ou com `@` |
| R7 | usar caminhos com `pathlib`, relativos à pasta do programa (`Path("dados") / "contatos.json"`), nunca `C:\...` |
| R8 | dividir o código nos quatro arquivos da tabela acima, com docstrings |
| R9 | ter um `README.md` com: como rodar, o que cada arquivo tem, **uma tabela de como cada erro é tratado** e como testar a recuperação |

### Regras

- Nada de banco de dados ou classes.
- Trate **só os erros que você sabe resolver**, cada um com o seu `except`. Nada de `except:` sozinho, que esconde bugs.
- Pode pedir ajuda para entender um erro. Não pode copiar solução pronta (nem de colega, nem de IA).

### Dicas para começar

1. Copie o seu `desafio_m02` para `desafio_m03` e confira que tudo ainda funciona.
2. Crie `salvar(agenda)` e chame depois do cadastrar. Abra o `contatos.json` para ver.
3. Crie `carregar()` e use no começo do `main()`. Feche e abra: os contatos voltaram?
4. Trate o arquivo inexistente (apague a pasta `dados` e rode).
5. Faça o backup no `salvar` e a recuperação no `carregar`. Estrague o arquivo de propósito para testar.
6. Crie `entrada.py` e troque os `input` do `main.py`.

| Preciso de… | Use |
|---|---|
| saber se o JSON está estragado | `json.load` lança `json.JSONDecodeError`, que é um `ValueError` |
| copiar um arquivo | `destino.write_text(origem.read_text(encoding="utf-8"), encoding="utf-8")` |
| criar a pasta se não existir | `Path("dados").mkdir(exist_ok=True)` |
| ver se o arquivo existe | `caminho.exists()` |
| repetir até a entrada ficar boa | `while True` + `try`/`except ValueError` + `return` |
| ignorar espaços nas pontas | `texto.strip()` |

### Teste antes de entregar

- [ ] apague a pasta `dados` e rode → "agenda vazia", sem traceback
- [ ] cadastre Ana, saia e rode de novo → Ana continua lá
- [ ] cadastre Bia → existe `contatos_backup.json` só com a Ana
- [ ] escreva `quebrado` dentro do `contatos.json` e rode → aviso + Ana recuperada do backup
- [ ] estrague também o backup → aviso + agenda vazia, sem traceback
- [ ] digite `abc` e `9` no menu → pergunta de novo
- [ ] nome só com espaços → pergunta de novo; e-mail `ana.email` → pergunta de novo
- [ ] cadastre `José` e abra o JSON → o acento aparece certo (não `\u00e9`)
- [ ] copie a pasta `desafio_m03` para outro lugar e rode de dentro dela → funciona sem mudar nada

### Extras (opcionais)

- **Histórico de backups:** guarde `dados/backups/contatos_2026-11-16_20-30-05.json` (com `datetime.now().strftime(...)`) e mantenha só os 5 mais recentes.
- **Exportar para CSV:** opção 6 que gera `dados/contatos.csv` para abrir no Excel (`csv.DictWriter`).
- **Estatísticas:** com `Counter`, os domínios de e-mail mais usados.
- **Restaurar:** opção 7 que troca o `contatos.json` pelo backup, pedindo confirmação.

### Avaliação

| Critério | Peso |
|---|---|
| Persistência e backup funcionando (R1 a R4) | 4 |
| Entradas validadas, sem nenhum traceback nos testes acima (R5, R6) | 3 |
| Organização e caminhos portáveis (R7, R8) | 1 |
| README com a tabela de erros (R9) | 2 |
| Extras | até +1 |

> Este mesmo enunciado está em [aulas/M03_arquivos_excecoes_biblioteca/desafio/apostila.md](aulas/M03_arquivos_excecoes_biblioteca/desafio/apostila.md).

## Critérios para avançar

- [ ] Lê e grava dados com segurança básica
- [ ] Trata erros de modo explícito
- [ ] Usa `with` e explica fechamento de recursos
