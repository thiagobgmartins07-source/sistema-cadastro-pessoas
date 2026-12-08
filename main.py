from crud import (
    criar_banco,
    cadastrar_pessoa,
    listar_pessoas,
    atualizar_pessoa,
    excluir_pessoa,
    buscar_pessoa_por_nome,
)


def exibir_menu():
    print("\n" + "=" * 34)
    print("         SISTEMA DE CADASTRO")
    print("=" * 34)
    print("1 - Cadastrar pessoa")
    print("2 - Listar pessoas")
    print("3 - Atualizar pessoa")
    print("4 - Excluir pessoa")
    print("5 - Buscar pessoa por nome")
    print("0 - Sair")
    print("=" * 34)


def main():
    if not criar_banco():
        print("Não foi possível iniciar o sistema.")
        return

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_pessoa()
        elif opcao == "2":
            listar_pessoas()
        elif opcao == "3":
            atualizar_pessoa()
        elif opcao == "4":
            excluir_pessoa()
        elif opcao == "5":
            buscar_pessoa_por_nome()
        elif opcao == "0":
            print("\nEncerrando o sistema...")
            break
        else:
            print("\n[ERRO] Opção inválida. Escolha um valor entre 0 e 5.")

        input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
