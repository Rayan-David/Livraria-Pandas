import pandas as pd

#Lê o o arquivo e mostre o começo e o tamanho 
livros = pd.read_csv("livros.csv")
print(livros.head())
print(livros.shape)

# Nova coluna: quantidade x preço
livros["total"] = livros["quantidade"] * livros["preco"]
print(livros[["livro", "quantidade", "preco", "total"]].head())