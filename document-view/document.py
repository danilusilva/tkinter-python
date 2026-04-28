# Lista para armazenar todos os atendentes, inicia vazia.
atendentes = []

# Função para adicionar um atendente à lista.
def adicionar_atendente(nome):
    # Verifica se o nome do atendente é válido (não vazio e não duplicado).
    if not nome:
        return "Erro: O nome do atendente não pode ser vazio."
    
    if nome in [a["nome"] for a in atendentes]:
        return "Erro: O atendente já está cadastrado."
    
    # Cria um dicionário para o atendente e adiciona à lista de atendentes.
    atendentes.append({"nome": nome, "vendas": 0})
    return "Atendente adicionado com sucesso."

# Função para resetar a lista de atendentes.
def resetar_atendentes():
        # Limpa a lista de atendentes.
        atendentes.clear()

# Função para incrementar vendas
def incrementar_vendas(indice):
    atendentes[indice]["vendas"] += 1
    
def obter_atendentes():
    return atendentes