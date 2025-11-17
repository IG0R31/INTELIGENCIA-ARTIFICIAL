    from abc import ABC, abstractmethod

    class Agente_abstrato(ABC):
        #Iniciando meu agente para começar as tarefas
        @abstractmethod
        def __init__(self, ambiente):
            pass

        #Incia sua percepção do ambiente ao perceber que a jarra de 4L não está com 2L  
        #Aqui posso iniciar o incentivo a busca (PRIMEIRO VOU FAZER ELE TER CERTEZA DOQ ESTÁ PROCURANDO)
        @abstractmethod
        def perceber(self):
            pass


        #Caso realmente o agente tenha encontrado, inicio aqui então minha busca em largura
        #Aplicação do exercício anterior 'PROBLEMA_JARRA' 
        @abstractmethod
        def busca_largura(self):
            pass

        #Tradução e Definição das ações do meu Agente, visto que em Busca_largura tenha algum resultado retirado
        @abstractmethod
        def agir(self):
            pass