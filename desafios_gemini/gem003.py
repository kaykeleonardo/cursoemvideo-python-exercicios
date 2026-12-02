class FonteArquivo:
    def __init__(self, caminho:str, codificacao:str ="utf-8"):
        self.__caminho = None
        self.caminho = caminho
        self.__codificacao = None
        self.codificacao = codificacao


    @property
    def caminho(self):
        return self.__caminho

    @caminho.setter
    def caminho(self, valor:str):
        valor = valor.strip()
        if not isinstance(valor, str):
            raise TypeError(f"Valor não pode ser instanciado pois não é uma String")
        elif valor == '':
            raise ValueError("String vazia, instaciação inválida")
        else:
            self.__caminho = valor

    @property
    def codificacao(self):
        return self.__codificacao

    @codificacao.setter
    def codificacao(self, valor:str):
        if not isinstance(valor, str):
            raise TypeError(f"Valor não pode ser instanciado pois não é uma String")
        elif valor == '':
            raise ValueError("String vazia, instaciação inválida")
        else:
            self.__codificacao = valor

    def descricao(self):
        return f"{self.__class__.__name__}(caminho='{self.caminho}', codificação='{self.codificacao}')"

    def __repr__(self):
        return (f"{self.__class__.__name__}={self.caminho}" 
                f"codificacao={self.codificacao}, ")


class FonteCSV(FonteArquivo):
    def __init__(self, caminho, codificacao = "utf-8", separador:str = ','):
        super().__init__(caminho, codificacao)
        self.__separador = None
        self.separador = separador

    @property
    def separador(self):
        return self.__separador

    @separador.setter
    def separador(self,valor):
        if not isinstance(valor, str):
            raise TypeError(f"Valor não pode ser instanciado pois não é uma String")
        elif valor == '':
            raise ValueError("String vazia, instaciação inválida")
        else:
            self.__separador = valor

    def descricao(self):
        return f"{self.__class__.__name__}(caminho='{self.__caminho}', codificação='{self.__codificacao}') | separador={self.separador}"

    def __repr__(self):
        return (f"{self.__class__.__name__}={self.caminho}" 
                f"codificacao={self.codificacao}, "
                f"separador={self.separador}")

class FonteJSON(FonteArquivo):
    def __init__(self, caminho, codificacao = "utf-8", linhas_por_objeto:bool = False):
        super().__init__(caminho, codificacao)
        self.__linhas_por_objeto = None
        self.linhas_por_objeto = linhas_por_objeto

    @property
    def linhas_por_objeto(self):
        return self.__linhas_por_objeto

    @linhas_por_objeto.setter
    def linhas_por_objeto(self, tipo):
        if not isinstance(tipo, bool):
            raise TypeError("Tipo de dado não aceito.")
        self.__linhas_por_objeto = tipo

    def descricao(self):
        return f"{self.__class__.__name__}(caminho='{self.__caminho}', codificação='{self.__codificacao}') | linhas_por_objeto={self.linhas_por_objeto}"

    def __repr__(self):
        return (f"{self.__class__.__name__}={self.caminho}" 
                f"codificacao={self.codificacao}, "
                f"linhas_por_objeto={self.linhas_por_objeto}")

csv_fonte = FonteCSV("vendas.csv", separador=";")
print(csv_fonte.caminho)
print(csv_fonte.separador)
print(csv_fonte.descricao())