import sqlite3

busca = input("O que você procura: ")

try:
    with sqlite3.connect("MeuBanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute(f"SELECT * FROM amigos WHERE nome LIKE ? ", (f"%{busca}%",))

        contador = 0
        for contador,amigo in enumerate(cur,start=1):
            print(f"{amigo['nome']} nasceu em {amigo['nascimento']}")

        print(f"Ao todo encontrei {contador} amigos com '{busca}'")
except sqlite3.Error as erro:
    print(f"Falha no banco: {erro}")
except Exception as erro:
    print(f"Algo deu errado {erro}")


print("Acabou")