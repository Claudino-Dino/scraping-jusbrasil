import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By

# FUNÇÕES TABELA
def criar_tabela(lista_nomes, lista_mencoes):
    if (len(lista_nomes) != len(lista_mencoes)):
        print("Listas com tamanhos diferentes!")
        return None
        
    tabela = pd.DataFrame(
    {
        "nome": pd.Series(lista_nomes),
        "mencao": pd.Series(lista_mencoes)
    })
    return tabela


# FUNÇÕES SCRAPING
def pegar_dados():
    elementos = navegador.find_elements(By.CLASS_NAME, 'snippet-header_root__o3qAx')
    nomes = []
    mencoes = []
    
    for elemento in elementos:
        nome, mencao = elemento.text.splitlines()
        nomes.append(nome)
        mencoes.append(mencao)
    
    return nomes, mencoes

def avancar(nome, i):
    navegador.get(f"https://www.jusbrasil.com.br/nome/busca?q={nome}&p={i}")


# MAIN
lista_nomes = []
lista_mencoes = []

nome = input("Digite o nome: ")

navegador = webdriver.Chrome()
navegador.get(f"https://www.jusbrasil.com.br/nome/busca?q={nome}")


for i in range(1, 3):
    nomes, mencoes =  pegar_dados()
    lista_nomes.append(nomes)
    lista_mencoes.append(mencoes)
    avancar(nome,i)

lista_nomes_mesclado = [nome for nomes in lista_nomes for nome in nomes]
lista_mencoes_mesclado = [mencao for mencoes in lista_mencoes for mencao in mencoes]

import pandas as pd

tabela = pd.DataFrame(
    {
        "nome": pd.Series(lista_nomes_mesclado),
        "mencao": pd.Series(lista_mencoes_mesclado)
    })
