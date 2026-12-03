import sqlite3


busca = input("Quem você está procurando? ").strip()

try:
    with sqlite3.connect('meubanco.db') as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT * FROM amigos WHERE nome LIKE ?", (f"%{busca}%",))

        #lista = cur.fetchall() #Todos
        #print(lista)

        total = 0
        for total, amigo in enumerate (cur, start=1):
            print(f"{amigo[0]} - {amigo['nome']} nasceu em {amigo['nascimento']}")

        print(f"Total de Amigos: {total} com '{busca}'")
except sqlite3.Error as erro:
    print(f'Falha no banco: {erro}')
except Exception as erro:
    print(f"Algo deu errado no item {erro}")

print("ACABOU!")