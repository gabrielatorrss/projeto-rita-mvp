from models.pedido_model import calcular_pedido
from utils.validacoes import (
    ler_texto, ler_numero, ler_peso, ler_tipo_carga,
    ler_data, ler_inteiro,
)
from database.banco import salvar_pedidos
from controllers.cadastro_controller import listar_historico


def buscar_por_id(pedidos, id_pedido):
    """Devolve o pedido com esse ID, ou None se não existir."""
    for pedido in pedidos:
        if pedido["id"] == id_pedido:
            return pedido
    return None


def atualizar_pedido(pedidos):
    """RF07: escolhe o ID, corrige os campos e recalcula tudo."""
    if len(pedidos) == 0:
        print("\nNenhum pedido para atualizar.")
        return

    listar_historico(pedidos)
    pedido = buscar_por_id(pedidos, ler_inteiro("\nDigite o ID do pedido: "))
    if pedido is None:
        print("Pedido não encontrado.")
        return

    while True:
        print("\nO que deseja corrigir?")
        print("1 - Nome do agricultor")
        print("2 - Propriedade")
        print("3 - Cidade de origem")
        print("4 - Cidade de destino")
        print("5 - Tipo de carga")
        print("6 - Peso (kg)")
        print("7 - Distância (km)")
        print("8 - Data da viagem")
        print("0 - Terminar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            pedido["agricultor"] = ler_texto("Novo nome do agricultor: ")
        elif opcao == "2":
            pedido["propriedade"] = ler_texto("Nova propriedade: ")
        elif opcao == "3":
            pedido["origem"] = ler_texto("Nova cidade de origem: ")
        elif opcao == "4":
            pedido["destino"] = ler_texto("Nova cidade de destino: ")
        elif opcao == "5":
            pedido["carga"] = ler_tipo_carga()
        elif opcao == "6":
            pedido["peso_kg"] = ler_peso("Novo peso (kg): ")
        elif opcao == "7":
            pedido["distancia_km"] = ler_numero("Nova distância (km): ")
        elif opcao == "8":
            pedido["data"] = ler_data("Nova data (DD/MM/AAAA): ")
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")

    calcular_pedido(pedido)  
    salvar_pedidos(pedidos)
    print("Pedido atualizado com sucesso!")
def excluir_pedido(pedidos):
    if len(pedidos) == 0:
        print("\nNenhum pedido para excluir.")
        return

    listar_historico(pedidos)
    pedido = buscar_por_id(pedidos, ler_inteiro("\nDigite o ID do pedido: "))

    if pedido is None:
        print("Pedido não encontrado.")
        return

    confirmacao = input(f"Excluir o pedido {pedido['id']} de {pedido['agricultor']}? (s/n): ").strip().lower()

    if confirmacao == "s":
        pedidos.remove(pedido)
        salvar_pedidos(pedidos)
        print("Pedido excluído.")
    else:
        print("Exclusão cancelada.")
