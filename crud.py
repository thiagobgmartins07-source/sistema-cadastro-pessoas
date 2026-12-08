import sqlite3
from contextlib import contextmanager

NOME_BANCO = "cadastro.db"


@contextmanager
def conectar():
    """Abre a conexão, confirma a transação e fecha o banco ao terminar."""
    db = sqlite3.connect(NOME_BANCO)
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def criar_banco():
    """Cria a tabela de pessoas caso ela ainda não exista."""
    try:
        with conectar() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS pessoas (
                    cod INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    altura REAL NOT NULL
                )
            """)
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao criar o banco: {erro}")
        return False


def _buscar_pessoas_por_nome(nome):
    """Retorna as pessoas cujo nome contém o texto informado."""
    with conectar() as db:
        cursor = db.execute(
            "SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome",
            (f"%{nome}%",)
        )
        return cursor.fetchall()


def _exibir_pessoas(pessoas):
    """Mostra uma lista de pessoas em formato de tabela simples."""
    print("\n----- PESSOAS ENCONTRADAS -----")
    print(f"{'CÓDIGO':<8} {'NOME':<28} {'ALTURA':>8}")
    print("-" * 47)

    for cod, nome, altura in pessoas:
        print(f"{cod:<8} {nome:<28} {altura:>7.2f} m")


def _ler_altura(mensagem):
    """Lê e valida uma altura. Retorna None quando o valor é inválido."""
    valor = input(mensagem).strip().replace(",", ".")

    try:
        altura = float(valor)
    except ValueError:
        print("[ERRO] Digite uma altura numérica.")
        return None

    if not 0.30 < altura <= 3.00:
        print("[ERRO] Altura incoerente. Informe um valor maior que 0,30 m e até 3,00 m.")
        return None

    return altura


def cadastrar_pessoa():
    print("\n==== NOVO CADASTRO DE PESSOA ====")

    nome = input("Nome: ").strip()
    if not nome:
        print("[ERRO] O nome é obrigatório.")
        return False

    altura = _ler_altura("Altura (metros): ")
    if altura is None:
        return False

    try:
        with conectar() as db:
            db.execute(
                "INSERT INTO pessoas (nome, altura) VALUES (?, ?)",
                (nome, altura)
            )
        print(f"Cadastro de {nome} realizado com sucesso!")
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha no cadastro: {erro}")
        return False


def listar_pessoas():
    try:
        with conectar() as db:
            cursor = db.execute(
                "SELECT cod, nome, altura FROM pessoas ORDER BY nome"
            )
            pessoas = cursor.fetchall()

        if not pessoas:
            print("\nNenhuma pessoa foi cadastrada.")
            return True

        print("\n---- LISTA DE PESSOAS ----")
        _exibir_pessoas(pessoas)
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha na listagem: {erro}")
        return False


def buscar_pessoa_por_nome():
    nome = input("\nNome para procurar: ").strip()
    if not nome:
        print("[ERRO] Digite um nome para realizar a busca.")
        return False

    try:
        pessoas = _buscar_pessoas_por_nome(nome)

        if not pessoas:
            print("Nenhuma pessoa foi encontrada.")
            return True

        _exibir_pessoas(pessoas)
        return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha na busca: {erro}")
        return False


def atualizar_pessoa():
    nome = input("\nNome da pessoa que deseja atualizar: ").strip()
    if not nome:
        print("[ERRO] Digite um nome.")
        return False

    try:
        pessoas = _buscar_pessoas_por_nome(nome)
        if not pessoas:
            print("Pessoa não encontrada.")
            return False

        _exibir_pessoas(pessoas)
        cod_texto = input("\nDigite o código da pessoa que apareceu na busca: ").strip()
        if not cod_texto.isdigit():
            print("[ERRO] Código inválido.")
            return False

        cod = int(cod_texto)
        codigos_encontrados = [pessoa[0] for pessoa in pessoas]
        if cod not in codigos_encontrados:
            print("[ERRO] Escolha um código que apareceu na busca.")
            return False

        print("\n1 - Atualizar nome")
        print("2 - Atualizar altura")
        opcao = input("O que deseja atualizar? ").strip()

        if opcao == "1":
            novo_nome = input("Novo nome: ").strip()
            if not novo_nome:
                print("[ERRO] O nome não pode ficar vazio.")
                return False

            with conectar() as db:
                cursor = db.execute(
                    "UPDATE pessoas SET nome = ? WHERE cod = ?",
                    (novo_nome, cod)
                )

        elif opcao == "2":
            nova_altura = _ler_altura("Nova altura (metros): ")
            if nova_altura is None:
                return False

            with conectar() as db:
                cursor = db.execute(
                    "UPDATE pessoas SET altura = ? WHERE cod = ?",
                    (nova_altura, cod)
                )
        else:
            print("[ERRO] Opção inválida.")
            return False

        if cursor.rowcount:
            print("Pessoa atualizada com sucesso!")
            return True

        print("Nenhuma alteração foi realizada.")
        return False

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao atualizar: {erro}")
        return False


def excluir_pessoa():
    nome = input("\nNome da pessoa que deseja excluir: ").strip()
    if not nome:
        print("[ERRO] Digite um nome.")
        return False

    try:
        pessoas = _buscar_pessoas_por_nome(nome)
        if not pessoas:
            print("Pessoa não encontrada.")
            return False

        _exibir_pessoas(pessoas)
        cod_texto = input("\nDigite o código da pessoa que apareceu na busca: ").strip()
        if not cod_texto.isdigit():
            print("[ERRO] Código inválido.")
            return False

        cod = int(cod_texto)
        codigos_encontrados = [pessoa[0] for pessoa in pessoas]
        if cod not in codigos_encontrados:
            print("[ERRO] Escolha um código que apareceu na busca.")
            return False

        confirmar = input("Tem certeza que deseja excluir? (s/n): ").strip().lower()
        if confirmar != "s":
            print("Exclusão cancelada.")
            return True

        with conectar() as db:
            cursor = db.execute(
                "DELETE FROM pessoas WHERE cod = ?",
                (cod,)
            )

        if cursor.rowcount:
            print("Pessoa excluída com sucesso!")
            return True

        print("Não foi possível excluir a pessoa.")
        return False

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao excluir: {erro}")
        return False
