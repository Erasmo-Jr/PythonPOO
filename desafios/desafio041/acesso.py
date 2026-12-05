import sqlite3
from datetime import date


busca = input("Quem você está procurando? ").strip()
hoje = date.today()

try:
    with sqlite3.connect('meubanco.db') as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT * FROM amigos WHERE nome LIKE ?", (f"%{busca}%",))

        total = 0
        for total, amigo in enumerate (cur, start=1):
            txtnasc = amigo['nascimento']

            info_nasc = ""
            if not txtnasc:
                info_nasc = "sem data de nascimento"
            else:
                try:
                    data = date.fromisoformat(str(txtnasc))

                    japassou = (hoje.month, hoje.day) >= (data.day, data.month)

                    idade = hoje.year - data.year - (0 if japassou else 1)

                    info_nasc = f"nasceu em {data.strftime('%d/%m/%Y')} e tem {idade} anos"
                except ValueError:
                    print("data inválida")

            print(f"{amigo[0]} - {amigo['nome']} {info_nasc}")
        print("-" * 30)
        if total == 0:
            print(f"Não encontrei ninguém com {busca} no nome!")
        elif total == 1:
            print(f"Encontrei apenas um amigo com {busca}")
        else:
            print(f"Total de Amigos: {total} com '{busca}'")
except sqlite3.Error as erro:
    print(f'Falha no banco: {erro}')
except Exception as erro:
    print(f"Algo deu errado no item {erro}")