# Durante a execução, valido:
# - Quantidade erros
# - Se está vazia
# - Se a resposta está para sair
# - Se a quantida de letra é maior que 1
# - Se errou ou acertou




palavra_original = "hello"
palavra_copia = [l.replace(l,"*") for l in palavra_original]
palavra_do_jogo = "".join(palavra_copia)
erros = 0
letra_inseridas = []

def vrf_qtd_erros(erros):
    if erros >= 5:
        return True
    else:
        return False


def vrf_str_vz(string):
    string = string.replace(" ","")
    if string == "":
        return True
    else:
        return False


def vrf_resp(resposta):
    resposta = resposta.replace(" ","")
    if resposta.lower() == "sair":
        return True
    else:
        return False

def vrf_qtd_ltr(resposta):
    if len(resposta) > 1:
        return True
    else:
        return False

def vrf_letra_usd(resposta):
    if resposta in letra_inseridas:
        return True
    else:
        return False

def vrf_acerto(resposta):
    if resposta in palavra_original:
        return True
    else:
        return False

while True:
    print(f"Total de erros - {erros}")
    if vrf_qtd_erros(erros):
        print("Fim de jogo")
        break

    inpt_resposta = input("Digite uma letra: ")
    if vrf_str_vz(inpt_resposta):
        print("Texto vázio")
        continue
    
    elif vrf_resp(inpt_resposta):
        print("Saindo do programa...")
        break
    
    elif vrf_qtd_ltr(inpt_resposta):
        print("Não pode haver mais que um caractere.")
        continue

    elif vrf_letra_usd(inpt_resposta):
        print("Letra já usada")
        continue
    
    elif vrf_acerto(inpt_resposta):
         print("Parabéns, você acertou uma letra")
         letra_inseridas.append(inpt_resposta)
         continue
    else:
        print("Você errou")
        erros +=1
    