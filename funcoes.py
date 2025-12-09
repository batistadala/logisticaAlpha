import csv
import os
import tkinter as tk
# os são as funções do sistema operacional (operational system)

dados_fretes = "dados_fretes.csv"
# dizendo o nome do arquivo

campo_fretes = ["Registro_frete","Origem","Destino","Cliente","Prduto","Status"]
# informar todos os campos do frete

# funções

# adicionar registro do frete - segurança pro sistema
# Abrir o formulário do frete - criar uma tela para add as infos
# salvar o frete - atualizar o csv

def abrir_formulario_frete():
    popup_frete = tk.Toplevel()
    popup_frete.title("Adicionar Fretes")
    popup_frete.geometry("350x350")

    labels_fretes = ["Registro_frete","Origem","Destino","Cliente","Prduto","Status"]
    fretes = {}

    # vou sequenciar campo com dados
    for campo_dados in labels_fretes:
        # para cada campo que o usuário digita
        tk.Label(popup_frete, text = campo_dados).pack(pady=5)
        # essa linha cria todos os textos para o usuário
        entrada_fretes= tk.Entry(popup_frete)
        #entry é o input(caixa de texto)
        entrada_fretes.pack()
        fretes[campo_dados] = entrada_fretes
        
    def salvar():
        dados = {campo_dados:fretes[campo_dados].get() for campo_dados in fretes }
        add_fretes(dados)
        #fechar automatico uma janela
        popup_frete.destroy()

    tk.Button(popup_frete, text="SALVAR",command=salvar).pack(pady=20)
    tk.Button(popup_frete, text="LIMPAR", pady=20).pack()

def add_fretes(registro):
    #para manipular o arquivo
    arquivo = os.path.isfile(dados_fretes)

    # add valores
    #sempre que usamos o with open informamos
    #1-arquivo, 2-modo, 3-novas linhas, 4-utf-8
    with open(dados_fretes, "a", newline="", encoding="utf-8") as arquivo_fretes:
        escrever = csv.DictWriter(arquivo_fretes, fieldnames=campo_fretes)
        # para adiionar os dados no csv
        escrever.writerow(registro)
