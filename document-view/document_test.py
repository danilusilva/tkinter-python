import document

def testar_adicao_e_duplicacao():
    document.resetar_atendentes()
    assert document.adicionar_atendente("Pessoa") == "Atendente adicionado com sucesso."
    assert document.adicionar_atendente("") == "Erro: O nome do atendente não pode ser vazio."
    assert document.adicionar_atendente("Pessoa") == "Erro: O atendente já está cadastrado."

def testar_incremento():
    document.resetar_atendentes()
    document.adicionar_atendente("Pessoa")
    document.incrementar_vendas(0)
    assert document.obter_atendentes()[0]["vendas"] == 1


if __name__ == "__main__":
    testar_adicao_e_duplicacao()
    testar_incremento()
    print("Todos os testes passaram!")