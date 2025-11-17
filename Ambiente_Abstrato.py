from abc import ABC, abstractmethod

class Ambiente_abstrato(ABC):
    #metodo para iniciar o meu Ambiente(Local esse necessáriamente feito em )
    @abstractmethod
    def __init__(self, tamanho):
        
        pass
    
    @abstractmethod
    def mostrar(self, agente_pos):
        pass

    #Retorna o estado inicial do ambiente
    @abstractmethod
    def estado_inicial(self):
        pass

    #Retorna as ações possíveis a partir de um estado
    @abstractmethod
    def acoes_possiveis(self, estado):
        pass
