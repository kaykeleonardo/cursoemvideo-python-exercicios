from classes import *

def main():
    u = [Usuario("José", "jjsilva@hotmail.com"), Usuario("Cleber", "clebinho@gmail.com")]
    a = [Aluno("Maria", "Administração", "3 ano"), Aluno("Fallen", "Csgo", "Mestrado")]

    exportar_dados(XML( ), u)


if __name__ == "__main__":
    main()