def formatar_dinheiro(valor):
    """139.5 -> 'R$ 139,50'"""
    return "R$ " + f"{valor:.2f}".replace(".", ",")


def exibir_menu():
    print("\n===== RITA - Rede Integrada de Transporte Agrícola =====")
    print("1 - Cadastrar pedido")
    print("2 - Histórico de pedidos")
    print("3 - Atualizar pedido")
    print("4 - Excluir pedido")
    print("5 - Sair")


def exibir_resumo(pedido):
    """RF04: mensagem simples para o agricultor depois do cadastro."""
    print(f"\nOlá, {pedido['agricultor']}!")
    print(f"Seu pedido de {pedido['peso_kg']:g} kg de {pedido['carga']} foi cadastrado.")
    print(f"Veículo indicado: {pedido['veiculo'].lower()}.")
    print(f"Frete estimado: {formatar_dinheiro(pedido['frete'])}.")
    print(f"Prioridade: {pedido['prioridade']}. {pedido['mensagem']}")


def exibir_pedido(pedido):
    """Mostra um pedido na lista do histórico (RF06)."""
    print("\n----------------------")
    print(f"ID: {pedido['id']}")
    print(f"Agricultor: {pedido['agricultor']} ({pedido['propriedade']})")
    print(f"Rota: {pedido['origem']} -> {pedido['destino']} ({pedido['distancia_km']:g} km)")
    print(f"Carga: {pedido['carga']} - {pedido['peso_kg']:g} kg")
    print(f"Data: {pedido['data']}")
    print(f"Veículo: {pedido['veiculo']}")
    print(f"Frete: {formatar_dinheiro(pedido['frete'])} (taxa RITA: {formatar_dinheiro(pedido['taxa'])})")
    print(f"Prioridade: {pedido['prioridade']}")

