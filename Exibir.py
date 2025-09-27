import pandas as pd,os

clear = lambda : os.system("cls" if os.name == "nt" else "clear")

def exibir():
    arquivo = pd.read_csv('Metacritic.csv')
    clear()
    print(arquivo.to_markdown())
    input("(Clique Enter para encerrar)")
    clear()

if __name__ == "__main__":
    exibir()