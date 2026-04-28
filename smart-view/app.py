import tkinter as tk
from tkinter import messagebox

# Lista para armazenar todos os atendentes, inicia vazia.
atendentes = []

# Função para adicionar um atendente à lista.
def adicionar_atendente():
    # Cria variável para receber o nome do atendente.
    nome = entrada_nome.get().strip()  # Remove espaços em branco

    if not nome:
        messagebox.showerror("Erro", "O nome do atendente não pode ser vazio.")
        return
    
    if nome in [a["nome"] for a in atendentes]:
        messagebox.showerror("Erro", "O atendente já está cadastrado.")
        return
    
    # Cria um dicionário para o atendente e adiciona à lista de atendentes.
    atendentes.append({"nome": nome, "vendas": 0})

    # Limpa o campo de entrada após adicionar o atendente.
    entrada_nome.delete(0, tk.END) 
    atualizar_interface()

# Função para resetar a lista de atendentes.
def resetar_atendentes():
    # Exibe uma mensagem de confirmação antes de limpar a lista de atendentes.
    if messagebox.askyesno("Confirmação", "Tem certeza que deseja resetar os atendentes?"):
        # Limpa a lista de atendentes.
        atendentes.clear()
        atualizar_interface()

# Função para incrementar vendas
def incrementar_vendas(indice):
    atendentes[indice]["vendas"] += 1
    atualizar_interface()

# Função para exibir os atendentes e suas vendas
def atualizar_interface():
    # Limpa o quadro de atendentes antes de atualizar.
    for widget in quadro_atendentes.winfo_children():
        widget.destroy()
    
    # Exibe cada atendente e suas vendas.
    for i, atendente in enumerate(atendentes):
        texto = f"{atendente['nome']} - Vendas: {atendente['vendas']}"
        rotulo = tk.Label(quadro_atendentes, text=texto)
        rotulo.grid(row=i, column=0, sticky="w")

        botao_incrementar = tk.Button(
            quadro_atendentes,
            text="Incrementar Vendas",
            command=lambda indice=i: incrementar_vendas(indice)
        )
        botao_incrementar.grid(row=i, column=1)

# Interface principal
janela = tk.Tk()
janela.title("Controle de vendas - Smart View")

# Cria um campo de entrada para o nome do atendente.
entrada_nome = tk.Entry(janela)

# Adiciona o campo de entrada à janela com um espaçamento vertical.
entrada_nome.pack(pady=5)

# Cria botão para adicionar atendente
botao_adicionar = tk.Button(janela, text="Adicionar Atendente", command=adicionar_atendente)
botao_adicionar.pack()

# Cria botão para resetar atendentes
botao_resetar = tk.Button(janela, text="Resetar Atendentes", command=resetar_atendentes)
botao_resetar.pack()

# Adiciona os botões à janela com um espaçamento vertical.
quadro_atendentes = tk.Frame(janela)

quadro_atendentes.pack(pady=10)

# Atualiza a interface para mostrar os atendentes e suas vendas.
atualizar_interface()


janela.mainloop()