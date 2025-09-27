import requests as r
import pandas as pd
from bs4 import BeautifulSoup
from Exibir import clear

def criar_MetacriticCsv():
    #headers serve para mostrar para à página web como se fosse um navegador, para ter a permissão do código html
    header = {'User-Agent': 'Mozzila/5.0 (Windows NT 10.0; Win64; x64) AppleWebKitÿ.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'}

    #listas vazias, que irão ser preenchidas com os valores das páginas.
    Jogos, anos, notas = [], [], []
    
    clear()
    
    #pegando até a quinta página
    for i in range(1, 6): 
        print(f"Pegando dados da {i}ª página...")
        #link url da página 'metacritic' , O {i} significa que ele irá pegar da primeira à quinta página do site, ao decorrer do loop
        url = r.get(f"https://www.metacritic.com/browse/game/?releaseYearMin=1958&releaseYearMax=2025&page={i}",headers=header)

        #Transformando o código html extraído pelo get em uma string.
        soup = BeautifulSoup(url.text, 'html.parser')
        
        #Extraindo e tratando Titulos dos jogos das páginas 
        Jogos_pagina = soup.find_all('h3') 
        Jogos_pagina = [ Jogo_pagina.text for  Jogo_pagina in  Jogos_pagina] 
        Jogos_pagina = [ Jogo_pagina[ Jogo_pagina.find('.') + 2:] for  Jogo_pagina in  Jogos_pagina] 
        Jogos +=  Jogos_pagina
        
        #Extraindo e tratando Data de Lançamento de jogos
        anos_pagina = soup.find_all('span', class_='u-text-uppercase') 
        anos_pagina = [ano_pagina.text.strip() for ano_pagina in anos_pagina] 
        anos_pagina = [int(ano_pagina[-4:]) for ano_pagina in anos_pagina] 
        anos += anos_pagina 

        #Extraindo e tratando Notas dos jogos
        notas_pagina = soup.find_all('span', attrs={'data-v-e408cafe': True}) 
        notas_pagina = [int(nota_pagina.text) for nota_pagina in notas_pagina] 
        notas += notas_pagina

    #Criação de um dicionário com chaves sendo as colunas e os valores as listas criadas.
    dados = {
             'Jogo': Jogos,
             'Ano': anos,
             'Nota': notas
             }

    #Criação de uma dataframe, onde começaremos a contar do indice 1, até o tamanho da lista.
    dados = pd.DataFrame(dados, index=list(range(1, len(Jogos) + 1)))
    
    #Renomeando a primeira coluna(index) como 'Colocação'.
    dados.index.rename('Colocação', inplace=True)

    #Salvando Arquivo.
    dados.to_csv('Metacritic.csv')
    print("Arquivo Metacritic.csv criado com sucesso!")
    input("(Clique Enter para prosseguir)")

if __name__ == "__main__":
    criar_MetacriticCsv()
