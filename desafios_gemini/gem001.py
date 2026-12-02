class MetricaDesempenho:
    def __init__(self, nome_etapa:str, registros_lidos:int=0, registros_validos:int=0):
        self.__nome_etapa = nome_etapa 
        self.__registros_lidos = None
        self.__registros_validos = None
        self.registros_lidos = registros_lidos
        self.registros_validos = registros_validos 

    @property
    def nome_etapa(self):
        return self.__nome_etapa

    @property
    def registros_lidos(self):
        return self.__registros_lidos

    @registros_lidos.setter
    def registros_lidos(self, valor):
        if valor < 0:
            raise ValueError(f"Proibido lançar valor negativos")
        else:
            self.__registros_lidos = valor

    @property
    def registros_validos(self):
        return self.__registros_validos

    @registros_validos.setter
    def registros_validos(self,valor):
        if valor < 0:
            raise ValueError(f"Proibido lançar valor negativos")
        elif valor > self.registros_lidos:
            raise ValueError(f"Valor de valido maior do que lidos")
        else:
            self.__registros_validos = valor

    @property
    def registros_descartados(self):
        descarte = self.__registros_lidos - self.__registros_validos
        if descarte <= 0:
            return "Todos os registros foram descartados"
        else:
            return f"Restaram {descarte} registros"

    def __repr__(self) -> str:
        return (
            f"MetricaDesempenho("
            f"nome_etapa={self.__nome_etapa!r}, "
            f"registros_lidos={self.__registros_lidos!r}, "
            f"registros_validos={self.__registros_validos!r})"
        )

m1 = MetricaDesempenho("etp1",8,6)
print(m1)
print([m1])
print(repr(m1))
        