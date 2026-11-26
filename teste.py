#Aqui vou desenvolver meu código de teste para a revisão .
# Lista (array) global para armazenar os dicionários de motores em memória
motores = []

def exibir_menu():
    print("\n" + "="*35)
    print("   SISTEMA DE CADASTRO DE MOTORES")
    print("="*35)
    print("1 - Cadastrar novo motor")
    print("2 - Listar todos os motores")
    print("3 - Buscar motor por código")
    print("4 - Atualizar dados de um motor")
    print("5 - Remover motor")
    print("0 - Sair")
    print("="*35)

def buscar_indice_por_codigo(codigo):
    """Função auxiliar que retorna o índice do motor na lista ou -1 se não existir."""
    for i, motor in enumerate(motores):
        if motor["codigo"] == codigo:
            return i
    return -1

def cadastrar_motor():
    print("\n--- NOVO CADASTRO ---")
    codigo = input("Código/Série do motor: ").strip().upper()
    
    if not codigo:
        print("Erro: O código não pode ficar em branco.")
        return

    if buscar_indice_por_codigo(codigo) != -1:
        print(f"Erro: Já existe um motor cadastrado com o código '{codigo}'.")
        return

    modelo = input("Modelo/Fabricante: ").strip()
    
    try:
        potencia = float(input("Potência (CV ou HP): "))
        rpm = int(input("Rotação (RPM): "))
        tensao = input("Tensão (ex: 220V/380V): ").strip()
    except ValueError:
        print("Erro: Potência e RPM devem ser valores numéricos. Cadastro cancelado.")
        return

    # Cria o registro e adiciona ao array
    novo_motor = {
        "codigo": codigo,
        "modelo": modelo,
        "potencia": potencia,
        "rpm": rpm,
        "tensao": tensao
    }
    motores.append(novo_motor)
    print(f"Sucesso! Motor '{codigo}' cadastrado.")

def listar_motores():
    print("\n--- LISTA DE MOTORES CADASTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(f"Cód: {m['codigo']} | Modelo: {m['modelo']} | "
              f"Potência: {m['potencia']} CV | RPM: {m['rpm']} | Tensão: {m['tensao']}")
    print(f"\nTotal de registros: {len(motores)}")

def buscar_motor():
    print("\n--- BUSCAR MOTOR ---")
    codigo = input("Digite o código do motor: ").strip().upper()
    indice = buscar_indice_por_codigo(codigo)

    if indice != -1:
        m = motores[indice]
        print("\nMotor encontrado:")
        print(f"  Código:   {m['codigo']}")
        print(f"  Modelo:   {m['modelo']}")
        print(f"  Potência: {m['potencia']} CV")
        print(f"  RPM:      {m['rpm']}")
        print(f"  Tensão:   {m['tensao']}")
    else:
        print("Motor não encontrado.")

def atualizar_motor():
    print("\n--- ATUALIZAR MOTOR ---")
    codigo = input("Digite o código do motor que deseja alterar: ").strip().upper()
    indice = buscar_indice_por_codigo(codigo)

    if indice == -1:
        print("Motor não encontrado.")
        return

    m = motores[indice]
    print("Pressione ENTER para manter o valor atual.")

    novo_modelo = input(f"Modelo [{m['modelo']}]: ").strip()
    nova_potencia = input(f"Potência [{m['potencia']}]: ").strip()
    novo_rpm = input(f"RPM [{m['rpm']}]: ").strip()
    nova_tensao = input(f"Tensão [{m['tensao']}]: ").strip()

    try:
        if novo_modelo:
            m["modelo"] = novo_modelo
        if nova_potencia:
            m["potencia"] = float(nova_potencia)
        if novo_rpm:
            m["rpm"] = int(novo_rpm)
        if nova_tensao:
            m["tensao"] = nova_tensao
        print("Dados atualizados com sucesso!")
    except ValueError:
        print("Erro: Valor numérico inválido informado. Algumas alterações não foram salvas.")

def remover_motor():
    print("\n--- REMOVER MOTOR ---")
    codigo = input("Digite o código do motor para remover: ").strip().upper()
    indice = buscar_indice_por_codigo(codigo)

    if indice != -1:
        removido = motores.pop(indice)
        print(f"Motor '{removido['codigo']} - {removido['modelo']}' removido com sucesso.")
    else:
        print("Motor não encontrado.")

def main():
    # Dados pré-cadastrados para facilitar seus testes iniciais
    motores.append({"codigo": "MTR-01", "modelo": "WEG W22", "potencia": 5.0, "rpm": 1750, "tensao": "220V/380V"})
    motores.append({"codigo": "MTR-02", "modelo": "Siemens 1LE0", "potencia": 10.0, "rpm": 3500, "tensao": "380V/660V"})

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_motor()
        elif opcao == "2":
            listar_motores()
        elif opcao == "3":
            buscar_motor()
        elif opcao == "4":
            atualizar_motor()
        elif opcao == "5":
            remover_motor()
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Ponto de entrada do programa
if __name__ == "__main__":
    main()