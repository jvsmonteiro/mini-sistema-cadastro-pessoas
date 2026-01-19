import funcoes


def criarNomeArquivo(nome):
    """
    Solicita ao usuário o nome de um arquivo e retorna esse nome com a extensão '.txt'.

    A função garante que o nome do arquivo não seja vazio. Caso o usuário não
    informe um nome válido, uma mensagem de erro será exibida e a pergunta
    será repetida até que um nome correto seja fornecido.

    Parâmetros:
        arq (str): Variável auxiliar para receber o nome digitado pelo usuário.

    Retorna:
        str: Nome do arquivo com a extensão '.txt'.
    """
    while True:
        try:
            nome = str(input("Qual o nome do arquivo? ")).strip()

            if nome == "":
                print("\033[31mERRO! Obrigatório que o arquivo tenha um nome!\033[m")
                continue              
        except KeyboardInterrupt:
            print("\033[31mERRO! O usuário preferiu não continuar!\033[m")
            break
        else:
            return nome + ".txt"


def arquivoExiste(nome):
    """
    -> Função responsável pela verificação da existência de um arquivo.
    
    :param nome: Nome do arquivo à ser verificado se existe ou não
    : return: retorna "True" caso o arquivo existe e "False" caso não exista.
    """
    try:
        a = open(nome, "rt")
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True
    
def criarArquivo(nome):
    """
    -> Função responsável pela criação de um arquivo. Caso haja algum erro, mostra ao usuário um print de erro.
    
    :param nome: nome do arquivo à ser criado definido pelo usuário.
    """
    try:
        a = open(nome, "wt+")
    except:
        print("Houve um erro na criação do arquivo")
    else:
        print(f"Arquivo {nome} criado com sucesso!")
    

def lerArquivo(nome):
    """
    Lê e exibe o contéudo de um arquivo de texto.
    
    :param nome: Nome ou caminho do arquivo que será aberto para leitura.
    """
    try:
        a = open(nome, "rt")
    except:
        print("Erro ao ler o arquivo!")
    else:
        funcoes.mensagem("PESSOAS CADASTRADAS")
        print(a.read())


# versão 4:
def adicionarInfoArquivo(nome):
        """
        Cadastra pessoas em um arquivo de texto, solicitando nome e idade via input.
        A função valida os dados informados, grava no arquivo e permite
        múltiplos cadastros até o usuário escolher sair.
        """      
        while True:
            while True:
                    nomePessoa = str(input("Nome: ")).strip().title()
                    if not nomePessoa.replace(" ", "").isalpha():
                        print("\033[31mERRO! Digite apenas letras para nome!\033[m")
                    else: 
                        break
            while True:
                    idade = str(input("Idade: "))
                    if not idade.isdigit():
                        print("\033[31mERRO! Digite apenas números para idade!\033[m")
                    else:
                        break
                                        
            try:
                with open(nome, "a+") as arq:
                    arq.write(f"{nomePessoa:<30} {idade:<3} anos\n")
                    print("Pessoa cadastrada com sucesso!")
            except FileNotFoundError:
                print("\033[31mERRO! Arquivo não encontrado.\033[m")
                continue
            except PermissionError:
                print("\033[31mERRO! Sem permissão para escrever no arquivo.\033[m")
                continue
            except Exception as erro:
                print(f"\033[31mOcorreu um erro inesperado: {erro}.\033[m")
                continue
                  
            while True:
                opcao = str(input("Você quer cadastrar uma nova pessoa? [s/n]")).strip().lower()
                if opcao in "sn":
                    break
                else:
                     print("\033[31mERRO! Digite apenas 's' ou 'n'!\033[m")
            if opcao == "n":
                print("Voltando ao menu principal...")
                break
                



















            
                


         































    