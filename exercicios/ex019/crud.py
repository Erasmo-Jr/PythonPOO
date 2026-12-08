import  sqlite3

NOME_BANCO = "cadastro.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
            return True
    except sqlite3.Error as erro:
        print(f"Falha ao criar banco de dados: {erro}")
        return False

def cadastro_em_massa():
    cad_pessoas = [
        ("1", "Erasmo", "1.74"),
        ("2", "Raimundo", "1.80"),
        ("3", "Gabriela", "1.74"),
        ("4", "Gustavo", "1.84"),
    ]

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.executemany("INSERT INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)", cad_pessoas)

    except sqlite3.Error as erro:
        print(f"Falha ao fazer cadastro em massa: {erro}")

def cadastrar_pessoa() -> bool:
    print("\n ==== NOVO CADASTRO DE PESSOA ====")

    # Leitura e validação dos dados
    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("[ERRO] O nome é um campo obrigatório!")
        return False

    val_altura = input("Altura (metros): ").strip().replace(",", ".")
    if not val_altura:
        print("[ERRO] A altura é um campo obrigatório!")
        return False

    try:
        altura = float(val_altura)
        if altura <= 0.30 or altura > 3.0:
            print("[ERRO] Valor incoerente para altura!")
            return False
    except ValueError:
        print("[ERRO] A altura precisa ser um número.")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("INSERT INTO pessoas (nome, altura) VALUES (?, ?)", (val_nome, val_altura))
            print(f"\n[OK] {val_nome} Cadastrado com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha no cadastro do banco {erro}")
        return False


def listar_pessoas() -> bool:
    print("\n --- LISTAGEM COMPLETA DE PESSOAS CADASTRADAS ---")
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas ORDER BY nome")
            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa foi cadastrada até agora.")
                return True

            print(f"\n" + "=" * 45)
            print(f"{'CÓD':<6} {'NOME':<28} {'ALTURA':>8}")
            print("-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            print(f"\n" + "=" * 45)

            return True
    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao acessar o banco: {erro}")
        return False

def atualizar_pessoa() -> bool:
    print("\n --- ATUALIZAÇÃO DE PESSOA ---")

    listar_pessoas()

    entrada_cod = input("Informe o código da pessoa que deseja atualizar: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] Código inválido")
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Pessoa com código {vcod} não encontrada.")
                return False

            nome_atual, altura_atual = pessoa
            print(f"\nDados atuais: {nome_atual} - {altura_atual:.2f}m")
            print("(Deixe em branco e aperte ENTER para manter o valor atual)")

            # Novo nome
            novo_nome = input(f"Novo nome [{nome_atual}]: ").strip()
            if not novo_nome:
                novo_nome = nome_atual

            # Nova altura
            entrada_altura = input(f"Nova altura [{altura_atual:.2f}]: ").strip().replace(",", ".")
            if not entrada_altura:
                nova_altura = altura_atual
            else:
                try:
                    nova_altura = float(entrada_altura)
                except ValueError:
                    print("[ERRO] A altura precisa ser um número.")
                    return False

                if nova_altura <= 0.30 or nova_altura > 3.0:
                    print("[ERRO] Valor incoerente para altura!")
                    return False

            # Se nada mudou, não precisa mexer no banco
            if novo_nome == nome_atual and nova_altura == altura_atual:
                print("[AVISO] Nenhuma alteração foi feita.")
                return True

            conf = input("Confirmar atualização? [S/N] ").strip().upper()
            if conf != "S":
                print("[AVISO] Atualização cancelada")
                return True

            cur.execute(
                "UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?",
                (novo_nome, nova_altura, vcod),
            )
            print(f"\n[OK] Cadastro de {novo_nome} atualizado com sucesso!")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao atualizar: {erro}")
        return False

def excluir_pessoa() -> bool:
    # Lista todos
    # Perguntar o ID da exclusão
    # Buscar se a pessoa existe
    # Mostrar os dados da Pessoa
    # Pedir confirmação
    # Excluir pessoa
    print("\n --- EXCLUSÃO DE PESSOAS ---")

    listar_pessoas()

    entrada_cod = input(f"Informe o código da pessoa que deseja excluir: ").strip()
    if not entrada_cod.isdigit():
        print("[ERRO] Código inválido")
        return False

    vcod = int(entrada_cod)
    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT nome, altura FROM pessoas WHERE cod = ?", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Pessoa com código {vcod} não encontrada.")
                return False

            vnome, valtura = pessoa

            print(f"\nEncontrei o registro {vnome} com {valtura:.2f}m de altura.")

            conf = input("Tem certeza que deseja excluir? [S/N]").upper()

            if conf != "S":
                print("[AVISO] Exclusão foi cancelada")
                return True

            cur.execute("DELETE FROM pessoas WHERE cod = ?", (vcod,))
            print(f"[AVISO] Acabei de excluir os dados de {vnome}")
            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao excluir: {erro}")
        return False


def buscar_pessoa_por_nome() -> bool:
    print("\n --- BUSCA DE PESSOA POR NOME ---")

    termo = input("Digite o nome (ou parte dele) para buscar: ")

    if not termo:
        print("[AVISO] Nenhum termo foi informado!")
        return False

    try:
        with sqlite3.connect(NOME_BANCO) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome;", (f"%{termo}%",))

            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa foi encontrada com '{termo}'.")
                return True

            print(f"\n" + "=" * 45)
            print(f"{'CÓD':<6} {'NOME':<28} {'ALTURA':>8}")
            print("-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")

            print(f"\n" + "=" * 45)

            return True

    except sqlite3.Error as erro:
        print(f"[ERRO] Falha ao buscar no banco: {erro}")
        return False
