# app.py
from fila import FilaFIFO, Cliente
from utils import ler_str, ler_float_nao_negativo, estimar_tempo_espera

def mostrar_menu() -> None:
    print("\n" + "=" * 60)
    print("Lanchonete Unip: Fila de Atendimento")
    print("-" * 60)
    print("[1] Adicionar Cliente")
    print("[2] Chamar próximo Cliente")
    print("[3] Exibir o nome do Cliente da vez")
    print("[4] Exibir Clientes")
    print("[5] Mostrar quantidade de Clientes")
    print("[6] Exibir o tempo de espera")
    print("[0] Encerrar App")
    print("="* 60)

def main() -> None:
    fila = FilaFIFO()
    print("=== Seja Bem Vindo a Unip Burguers ===")

    while True:
        mostrar_menu()
        opcao = input("Sua opção: ").strip()

        if opcao == "0":
            print("Encerrando App. Até depois...")
            break

        elif opcao == "1":
            nome = ler_str("Nome do Cliente: ")
            pedido = ler_str("Pedido: ")
            fila.enqueue(Cliente(nome=nome, pedido=pedido))
            print(f" {nome} - {pedido} entrou na fila.")

        elif opcao == "2":
            try:
                cliente = fila.dequeue()
                print(f" {cliente.nome} - {cliente.pedido} em atendimento.")
            except IndexError as e:
                print(f" {e} ")

        elif opcao == "3":
            try:
                prox = fila.peek()
                print(f" {prox.nome} - {prox.pedido} está na vez.")
            except IndexError as e:
                print(f" {e} ")

        elif opcao == "4":
            lista = fila.listar()
            if not lista:
                print("Nenhum cliente foi encontrado.")
            else:
                print("Clientes Aguardando: ")
                for i, c in enumerate(lista, start=1):
                    print(f"{i}. {c.nome} - pedido: {c.pedido}")

        elif opcao == "5":
            print(f" Tem {fila.size()} clientes na fila.")

        elif opcao == "6":
            if fila.size() == 0:
                print("Nenhum cliente foi encontrado. Tempo de espera é zero.")
            else:
                t_med = ler_float_nao_negativo("Tempo médio de atendimento (minutos): ")
                minutos = estimar_tempo_espera(fila.size(), t_med)
                print(f" Estimativa... ~{minutos:.1f} minutos(s).")

        else:
            print("Opção Inválida. Tente Novamente")

if __name__ == "__main__":
    main()