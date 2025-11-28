from Classes.Pessoa import Pessoa
from Classes.Pessoa import Cliente
from Classes.Pessoa import Proprietario 

class App:
    def __init__(self):
        self.pessoas = []
        
        self.id = 0
        while True:
            print("\n=== Sistema de Gestão Imobiliária ===")
            print("1 - Clientes")
            print("2 - Proprietários")
            print("3 - Corretores")
            print("4 - Imóveis")
            print("5 - Casas")
            print("6 - Apartamentos")
            print("0 - Sair")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                self.menuClientes()
            elif opc == "2":
                self.menuProprietarios()
            elif opc == "3":
                self.menuCorretores()
            
            else:
                print("Opção inválida!")


    def menuClientes(self):
        while True:
            print("\n--- Menu Clientes ---")
            print("1 - Cadastrar Cliente")
            print("2 - Exibir Cliente")
            print("3 - Atualizar Cliente")
            print("4 - Remover Cliente")
            
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                
                p = Pessoa("", "", "", "", "", "", True, "", "")
                self.pessoas.append(p.cadastrar("1", self.id))
                self.id = self.id + 1

            elif opc == "2":
                if not self.pessoas:
                    print("Nenhum cliente cadastrado!")
                else:
                    self.pessoas[0].exibir("1", self.pessoas)       
            
            elif opc == "3":
                if not self.pessoas:
                    print("Nenhum cliente cadastrado!")
                else:
                    self.pessoas[0].atualizar("1", self.pessoas)
            
            elif opc == "4":
                if not self.pessoas:
                    print("Nenhum cliente cadastrado!")
                else:
                    self.pessoas[0].remover("1", self.pessoas)

            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def menuProprietarios(self):
        while True:
            print("\n--- Menu Proprietários ---")
            print("1 - Cadastrar Proprietario")
            print("2 - Exibir Proprietario")
            print("3 - Atualizar Proprietario")
            print("4 - Remover Proprietario")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                p = Pessoa("", "", "", "", "", "", True, "", "")
                self.pessoas.append(p.cadastrar("2", self.id))
                self.id = self.id + 1

            elif opc == "2":
                if not self.pessoas:
                    print("Nenhum proprietario cadastrado!")
                else:
                    self.pessoas[0].exibir("2", self.pessoas)       
                        
            elif opc == "3":
                if not self.pessoas:
                    print("Nenhum proprietario cadastrado!")
                else:
                    self.pessoas[0].atualizar("2", self.pessoas)
                        
            elif opc == "4":
                if not self.pessoas:
                    print("Nenhum proprietario cadastrado!")
                else:
                    self.pessoas[0].remover("2", self.pessoas)

                            
            elif opc == "0":
                break

            else:
                print("Opção inválida!")      

    def menuCorretores(self):
        while True:
            print("\n--- Menu Corretores ---")
            print("1 - Cadastrar Corretor")
            print("2 - Exibir Corretor")
            print("3 - Atualizar Corretor")
            print("4 - Remover Corretor")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                p = Pessoa("", "", "", "", "", "", True, "", "")
                self.pessoas.append(p.cadastrar("3", self.id))
                self.id = self.id + 1

            elif opc == "2":
                if not self.pessoas:
                    print("Nenhum corretor cadastrado!")
                else:
                    self.pessoas[0].exibir("3", self.pessoas)       
                        
            elif opc == "3":
                if not self.pessoas:
                    print("Nenhum corretor cadastrado!")
                else:
                    self.pessoas[0].atualizar("3", self.pessoas)
                        
            elif opc == "4":
                if not self.pessoas:
                    print("Nenhum corretor cadastrado!")
                else:
                    self.pessoas[0].remover("3", self.pessoas)

                            
            elif opc == "0":
                break

            else:
                print("Opção inválida!")      
                    
   

    
if __name__ == "__main__":
    app = App()
    App()
