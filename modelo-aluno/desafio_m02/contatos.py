"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
import json
from pathlib import Path

ARQUIVO = Path("contatos.json")


def carregar_contatos():
    if ARQUIVO.exists():
        try:
            return json.loads(ARQUIVO.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("O arquivo de contatos está inválido. Começando uma lista nova.")
    return []


def salvar_contatos(contatos):
    ARQUIVO.write_text(
        json.dumps(contatos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def organizar(contatos):
    # Ordena sem diferenciar letras maiúsculas e minúsculas
    contatos.sort(key=lambda contato: contato["nome"].casefold())


def mostrar_contatos(contatos):
    organizar(contatos)

    if not contatos:
        print("\nSua lista de contatos está vazia.")
        return

    print("\n--- Contatos em ordem alfabética ---")
    for contato in contatos:
        print(f'{contato["nome"]} — {contato["telefone"]}')


def adicionar_contato(contatos):
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not telefone:
        print("Nome e telefone não podem ficar vazios.")
        return

    contatos.append({"nome": nome, "telefone": telefone})
    organizar(contatos)
    salvar_contatos(contatos)
    print(f"{nome} foi adicionado à lista.")


def buscar_contato(contatos):
    busca = input("Nome para buscar: ").strip().casefold()
    encontrados = [
        contato for contato in contatos
        if busca in contato["nome"].casefold()
    ]

    if encontrados:
        for contato in encontrados:
            print(f'{contato["nome"]} — {contato["telefone"]}')
    else:
        print("Nenhum contato encontrado.")


def main():
    contatos = carregar_contatos()
    organizar(contatos)

    while True:
        print("\n1. Ver contatos")
        print("2. Adicionar contato")
        print("3. Buscar contato")
        print("4. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            mostrar_contatos(contatos)
        elif opcao == "2":
            adicionar_contato(contatos)
        elif opcao == "3":
            buscar_contato(contatos)
        elif opcao == "4":
            salvar_contatos(contatos)
            print("Contatos salvos. Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
