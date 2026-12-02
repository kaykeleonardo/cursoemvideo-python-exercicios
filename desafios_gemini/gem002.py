class JanelaTempo:
    def __init__(self, inicio:int, fim:int):
        self.__inicio:int = None
        self.__fim:int = None
        self.__leituras = []

        if isinstance(inicio,int) and not isinstance(inicio, bool):
            self.__inicio = inicio
        else:
            raise TypeError(f"O valor inicial '{inicio}' não pode ser implementado.")
        
        if isinstance(fim, int) and fim >= self.__inicio and not isinstance(fim, bool):    
            self.__fim = fim
        else:
            raise TypeError(f"O valor final '{fim}' não pode ser implementado.")
        

    @property
    def inicio(self):
        return self.__inicio

    @property
    def fim(self):    
        return self.__fim
        
    @property
    def leituras(self):
        newlist =  self.__leituras[:]
        return newlist
    
    @property
    def media(self):
        if len(self.__leituras) < 1:
            return 0.0
        else:
            return sum(self.__leituras) / len(self.__leituras)

    def adiciona_leitura(self, valor):
        if isinstance(valor , float):
            self.__leituras.append(valor)
        elif isinstance(valor, int) and not isinstance(valor, bool):
            valor = float(valor)
            self.__leituras.append(valor)
        else:
            raise TypeError(f"Valor ({valor}) informado em formato incorreto")

    def __repr__(self):
        return(f"Inicio={self.inicio} "
               f"Fim={self.fim} "
               f"Lista={self.leituras} "
               f"Media={self.media}")

t = JanelaTempo(True,11)
t.adiciona_leitura(5)
print(t) 
