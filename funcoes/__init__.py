import arquivo



def mensagem(msg):
    """
    Função para printar uma mensagem personalizada.
    
    :param msg: Mensagem que o usuário vai digitar e posteriormente será printada 
    pela função de maneira personalizada.
    """
    titulo = msg

    print("=" * 50)
    print(titulo.center(50))
    print("=" * 50)



def menu():
    """
    Função para mostrar o menu com suas funcionaldiades.
    """
    mensagem("MENU PRINCIPAL")

    print("1 - Ver pessoas cadastradas")
    print("2 - Cadastrar nova pessoa")
    print("3 - Sair do sistema")
    print("=" * 50)




def sistema():
    """
    Função onde basicamente será executado todo o mini-sistema de cadastro de pessoas.
    """
    from time import sleep
    nome = ""
    nome_arquivo = arquivo.criarNomeArquivo(nome)

    if not arquivo.arquivoExiste(nome_arquivo):
        arquivo.criarArquivo(nome_arquivo)
        

    while True:
        menu() # Exibe o menu principal na tela
        try:
            opcao = int(input("Sua opção: "))

            if opcao == 1:
                # opção de listar o conteúdo de um arquivo
                arquivo.lerArquivo(nome_arquivo)
            elif opcao == 2:
                # Opção de cadastro de pessoas.
                arquivo.adicionarInfoArquivo(nome_arquivo)
            elif opcao == 3:
                # Opção de finalização do sistema.
                mensagem("Saindo do sistema... Até logo!")
                break
            elif opcao < 1 or opcao > 3:
                print(f"\033[31mERRO! Opção {opcao} não existe!\033[m")
            sleep(1) # Pausa de 1 segundo para melhorar a experiência visual
        except ValueError:
            # Captura erro caso o usuário digite algo que não seja número inteiro
            print("\033[31mERRO! Digite um número inteiro válido!\033[m")
            sleep(1)
        except KeyboardInterrupt:
            # Captura Ctrl+C ou interrupção de entrada
            print("\033[31mO usuário preferiu não escolher uma opção!\033[m")
            print("\033[31mFinalizando...!\033[m")
            break # Encerra o programa
        
    

