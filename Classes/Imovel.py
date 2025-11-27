class Imovel():

    def __init__(self, Id, Tipo, Endereco, Cep, Cidade, Estado, Disponivel, Area, Proprietario):
        self.Id = Id
        self.Tipo = Tipo
        self.Endereco = Endereco
        self.Cep = Cep
        self.Cidade = Cidade
        self.Estado = Estado
        self.Disponivel = Disponivel
        self.Area = Area
        self.Proprietario = Proprietario

   # def exibirInformacoes():

    #def atualizarImovel():

    #def verificarDisponibilidade():

    #def alugar():

   # def alterarStatus():

class Casa(Imovel):
    
    def __init__(self, Id, Valor, Area, NumeroComodos, TamanhoQuintal, ValorCondominio, EnergiaSolar, Proprietario, Endereco, Cep, Cidade, Estado):
        self.Id = Id
        self.Valor = Valor
        self.Area = Area
        self.NumeroComodos = NumeroComodos
        self.TamanhoQuintal = TamanhoQuintal
        self.ValorCondominio = ValorCondominio
        self.EnergiaSolar = EnergiaSolar
        
        super().__init__(self, Proprietario, Endereco, Cep, Cidade, Estado)
        self.Proprietario = Proprietario
        self.Endereco = Endereco
        self.Cep = Cep
        self.Cidade = Cidade
        self.Estado = Estado

   # def calcularValorAluguel():

   # def exibirInformacoes():

   # def AtualizarCasa():

    #def VerificarRegras():

   # def ListarComodos():

class Apartamento(Imovel):
    
    def __init__(self, Id, ValorAluguel, Area, NumeroAndar, ValorCondominio, Elevador, AceitaAnimais, Bloco, Endereco, Cep, Cidade, Estado):
        self.Id = Id
        self.ValorAluguel = ValorAluguel
        self.Area = Area
        self.NumeroAndar = NumeroAndar
        self.ValorCondominio = ValorCondominio
        self.Elevador = Elevador
        self.AceitaAnimais = AceitaAnimais
        self.Bloco = Bloco
        super().__init__(self, Endereco, Cep, Cidade, Estado)
        self.Endereco = Endereco
        self.Cep = Cep
        self.Cidade = Cidade
        self.Estado = Estado


    #def calcularValorAluguel():

    #def exibirInformacoes():

    #def atualizarApartamento():

    #def verificarRegras():
    
    #def listarComodos():
       


       
