import sqlite3
from datetime import date

busca = input("O que você procura: ")
hoje = date.today()

try:
    with sqlite3.connect("MeuBanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute(f"SELECT * FROM amigos WHERE nome LIKE ? ", (f"%{busca}%",))

        contador = 0
        for contador,amigo in enumerate(cur,start=1):
            nasc = amigo['nascimento']

            info_nasc = ""
            if not nasc:
                info_nasc = "sem data de nascimento"
            else:
                try:
                    data = date.fromisoformat(str(nasc))


                    japassou = (hoje.month, hoje.day) <= (data.month, data.day)
                    idade:int = hoje.year - data.year - (0 if japassou else 1)

                    info_nasc = f"nasceu em {data:%d/%m/%Y} e tem {idade} anos"
                except ValueError:
                    info_nasc = f"data inválida"
                print(f"{amigo['nome']} {info_nasc}")

        if contador == 0:
            print(f"Não encontrei ninguem com '{busca}' no nome.")
        elif contador == 1:
            print(f"Encontrei apenas um amigo com '{busca}'")
        else:
            print(f"Encontrei {contador} amigos com '{busca}'")

        print(f"Ao todo encontrei {contador} amigos com '{busca}'")
except sqlite3.Error as erro:
    print(f"Falha no banco: {erro}")
except Exception as erro:
    print(f"Algo deu errado {erro}")


print("Acabou")