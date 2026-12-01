from models.pedido_model import calcular_pedido
from utils.validacoes import (
    ler_texto,
    ler_numero,
    ler_peso,
    ler_tipo_carga,
    ler_data,
)
from database.banco import salvar_pedidos, proximo_id
from views.menu_view import exibir_resumo, exibir_pedido


def cadastrar_pedido(pedidos):
    """RF01: pede os dados, calcula, guarda na lista e salva no JSON."""
    print("\n--- NOVO PEDIDO ---")
    pedido = {
        "id": proximo_id(pedidos),
        "agricultor": ler_texto("Nome do agricultor: "),
        "propriedade": ler_texto("Nome do sítio/propriedade: "),
        "origem": ler_texto("Cidade de origem: "),
        "destino": ler_texto("Cidade de destino: "),
        "carga": ler_tipo_carga(),
        "peso_kg": ler_peso("Peso estimado (kg): "),
        "distancia_km": ler_numero("Distância da viagem (km): "),
        "data": ler_data("Data da viagem (DD/MM/AAAA): "),
    }
    calcular_pedido(pedido)  # veículo, frete, taxa e prioridade
    pedidos.append(pedido)
    salvar_pedidos(pedidos)
    exibir_resumo(pedido)  # RF04


def listar_historico(pedidos):
    """RF06: mostra todos os pedidos, do mais recente para o mais antigo."""
    if len(pedidos) == 0:
        print("\nNenhum pedido cadastrado ainda.")
        return

    print("\n=== HISTÓRICO DE PEDIDOS ===")
    for pedido in reversed(pedidos):
        exibir_pedido(pedido)

