import tkinter as tk
# tk inter é uma biblioteca de interface gráfica para python
from tkinter import ttk
# o ttk é o widgets do python (coisas que posso interagir)
from funcoes import *

# vamos criar a nossa tela
root= tk.Tk()
# cria a tela principal do sistema
root.title("Projeto scrum - logistica")
#criar o tamanho da tela ("largura x altura")
root.geometry("400x300")

#--- CABEÇALHO ---
cabecalho = ttk.Label(
    #qual tela ele vai
    root,
    #qual a informação
    text="Logitica Alpha",
    # qual a fonte
    font=("Arial", 20, "bold")
)
#atribuir na tela
cabecalho.pack(pady=20)
# --- FIM DO CABEÇALHO ---

#--- INFORMAÇÃO ---
informacao = ttk.Label(
    #qual tela ele vai
    root,
    #qual a informação
    text="Frete mais rápido é aqui",
    # qual a fonte
    font=("Arial", 10, "italic" )
    
)
#atribuir na tela
informacao.pack(pady=5)
# --- FIM DA INFORMAÇÃO ---


# ---criar a área dos botões (é tipo uma div do html)
tela_btn = ttk.Frame(root)
# criei um espaço para os botões e coloquei natela principal (root)
tela_btn.pack(pady=20)

#---criar os botões
btn_ver_frete =ttk.Button(tela_btn, text="Ver Fretes")
# ttk.Button(ONDE, TEXTO)
btn_add_frete =ttk.Button(tela_btn, text="ADD Frete", command=abrir_formulario_frete)
btn_ver_cliente =ttk.Button(tela_btn, text="Ver Clientes")
btn_add_cliente =ttk.Button(tela_btn, text="ADD Cliente")

# --- Exibir os btns
#para ver os btns eu crio uma tabela e falo qual linha e qual coluna vai exibir
btn_ver_frete.grid(row = 0, column=0, pady=10, padx=10)
btn_add_frete.grid(row = 1, column=0, pady=10, padx=10)
btn_ver_cliente.grid(row = 0, column=1, pady=10, padx=10)
btn_add_cliente.grid(row = 1, column=1, pady=10, padx=10)

#Para ver a tela
root.mainloop()