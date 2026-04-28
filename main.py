import random
import datetime

# Fila de módulos em órbita (principal)
landing_queue = []

# Lista de módulos já pousados
landed_list = []

# Lista de espera organizada em ordem de prioridade para pouso
waiting_list = []

# Lista de módulos em estado de alerta por nível de combustível
alert_list = []

# Lista de módulos rejeitados temporariamente, prioritária para pouso em relação aos da fila de módulos em órbita
rejected_list = []

# Número máximo de vagas disponíveis para módulos pousarem
max_vacancies = 10

# Tipos de módulos, nível de prioridade de cada tipo e sua respectiva tradução
module_types = ["housing", "energy", "med_sup", "sci_lab", "logistics"]
priority_map = [1, 2, 2, 3, 4]
module_types_translation = ["Habitação", "Energia", "Suporte Médico", "Laboratório Científico", "Logística"]

# INTERFACE
def show_main_menu():
    print("-------- Gerenciamento de Módulos --------\n")
    print("1- Adicionar módulo à fila de pouso")
    print("2- Ver módulos")
    print("3- Iniciar sequência de pouso")
    print("0- Sair\n")


def show_see_modules_menu():
    print("-------- Ver Módulos --------\n")
    print("1- Fila de pouso")
    print("2- Pousados")
    print("3- Lista de espera")
    print("4- Em alerta")
    print("5- Reavaliação prioritária")
    print("0- Voltar\n")


def show_see_modules_property_menu():
    print("-------- Buscar Módulo por: --------\n")
    print("1- Sem filtro")
    print("2- Prioridade")
    print("3- Nível de combustível")
    print("4- Massa")
    print("5- Nível de criticidade")
    print("6- Chegada na órbita")
    print("0- Voltar\n")


def show_see_modules_order_menu():
    print("-------- Ordem: --------\n")
    print("1- Crescente")
    print("2- Decrescente")
    print("0- Voltar\n")


def show_landing_sequence_menu():
    print("-------- Sequência de Pouso  --------")
    print("1- Organizar fila")
    print("2- Validar e liberar módulos para pouso")
    print("0- Voltar\n")

# FUNCIONALIDADES

# Mostrar módulos a partir de estrutura linear
def show_modules_list(m_list):
    for module in m_list:
        m_type_index = 0;

        for i in range(len(module_types)):
            if module_types[i] == module[1]:
                m_type_index = i
                break

        translated_type = module_types_translation[m_type_index]
        critic_level = ["Alta", "Média", "Baixa"]

        print(f"ID: {module[0]}")
        print(f"Tipo de módulo: {translated_type}")
        print(f"Nível de combustível: {module[3]}%")
        print(f"Massa: {module[4]}")
        print(f"Nível de criticidade: {critic_level[module[5] - 1]}")
        print(f"Chegada na órbita: {module[6]}\n")


def get_option(max = 1, min = 0):
    while True:
        option = int(input("Selecione uma opção: "))

        if option < min or option > max:
            continue
        
        return option


def generate_id():
    id = random.randint(100000, 999999)
    return id


def create_module(id, type, fuel, mass, critic_level):
    orbit_time = datetime.datetime.time(datetime.datetime.now())

    new_module = [
        # ID
        id,
        # Type
        module_types[type - 1],
        # Priority
        priority_map[type - 1],
        # Fuel level
        fuel,
        # Mass
        mass,
        # Critic level
        critic_level,
        # Orbit time
        orbit_time
    ]

    return new_module


# Sequencia de cadastro de módulos na fila de módulos em órbita
def add_module_to_landing_queue():
    id = generate_id()

    print("Selecione o tipo de módulo:\n")
    print("1- Habitação")
    print("2- Energia")
    print("3- Suporte Médico")
    print("4- Laboratório Científico")
    print("5- Logística\n")
    
    type_opt = get_option(5, 1)

    fuel = int(input("Nível de combustível (%): "))
    mass = int(input("Massa do módulo (kg): "))

    print("\nNível de criticidade da carga:\n")
    print("1- Alta")
    print("2- Média")
    print("3- Baixa\n")

    critic_level = get_option(3, 1)

    new_module = create_module(id, type_opt, fuel, mass, critic_level)

    landing_queue.append(new_module)

    print("\nMódulo adicionado com sucesso!\n")


# Algoritmo de busca selection sort baseado na propriedade e ordem escolhida pelo usuário
def get_modules_by(module_property, order, queue):
    result = [*queue]
    size = len(result)

    if module_property == 1:
        if order == "DESC":
            for l_index in range(size // 2):
                r_index = size - l_index - 1

                if l_index != r_index:
                    temp = result[l_index]
                    result[l_index] = result[r_index]
                    result[r_index] = temp

        return result

    for i in range(size - 1):
        minIndex = i

        for j in range(i + 1, size):
            if order == "DESC":
                if result[j][module_property] > result[minIndex][module_property]:
                    minIndex = j
            else:
                if result[j][module_property] < result[minIndex][module_property]:
                    minIndex = j

        temp = result[i]
        result[i] = result[minIndex]
        result[minIndex] = temp

    return result


# Tomada de decisão da ordem da busca de módulos
def choose_modules_order(module_property, queue):
    while True:
        show_see_modules_order_menu()
        option = get_option(2)
        order_map = ["ASC", "DESC"]

        if option == 0:
            break

        print()
        order = order_map[option - 1]

        modules = get_modules_by(module_property, order, queue)

        show_modules_list(modules)
        break


# Tomada de decisão da propriedade na busca de módulos
def choose_modules_by_property(queue):
    while True:
        show_see_modules_property_menu()
        option = get_option(6)

        match option:
            case 0:
                print()
                break

            case 1 | 2 | 3 | 4 | 5 | 6:
                print()
                choose_modules_order(option, queue)
                break

            case _:
                continue


# Tomada de decisão da fila desejada na busca de módulos
def see_modules():
    while True:
        show_see_modules_menu()
        option = get_option(5)

        match option:
            case 0:
                print()
                break

            case 1 | 2 | 3 | 4 | 5:
                print()
                queue = [landing_queue, landed_list, waiting_list, alert_list, rejected_list][option - 1]
                
                if len(queue) == 0:
                    print("Nenhum módulo presente nessa fila!\n")
                    continue

                choose_modules_by_property(queue)
                break

            case _:
                continue


# Preparação e organização da fila de módulos em órbita utilizando selection sort e inserindo a fila de rejeitados como prioritário
def get_organized_landing():
    organized = [*landing_queue]
    size = len(organized)

    for i in range(size - 1):
        best_index = i;

        for j in range(i + 1, size):
            current_module = organized[j]
            best_module = organized[best_index]

            if (
                    current_module[2] < best_module[2]
                    or (
                        current_module[2] == best_module[2]
                        and current_module[6] < best_module[6]
                    )
                ):
                best_index = j

        temp = organized[i]
        organized[i] = organized[best_index]
        organized[best_index] = temp

    organized = [*rejected_list, *organized]

    return organized


# Retira os módulos da fila de módulos em órbita organizada (em ordem de prioridade) e coloca na lista de espera
def organize_landing():
    organized_list = get_organized_landing()
    waiting_list.clear()

    for item in organized_list:
        waiting_list.append(item)

    landing_queue.clear()


# Valida vagas e situação de alerta, adiciona os módulos em situação
# de alerta na lista de alertas, retira da lista de espera e coloca
# na lista de módulos pousados os módulos que foram liberados.
# Módulos restantes são colocados na lista de rejeitados, tendo prioridade
# nas futuras sequências de pouso em relação à fila de módulos em órbita.
def validate_landing():
    count = 0
    temp = [*waiting_list]

    for module in temp:
        if len(landed_list) >= max_vacancies:
            print("Não há mais vagas para novos módulos. Direcionando módulos restantes para fila de reavaliação.")
            break

        if module[3] < 60:
            alert_list.append(module)

        landed_list.append(module)
        waiting_list.pop(0)
        count += 1

    rejected_list = [*waiting_list]
    cur_vacancies = max_vacancies - len(landed_list)

    if len(rejected_list) == 0:
        print("Todos os módulos efetuaram o pouso com sucesso!")
        print(f"Vagas disponíveis: {cur_vacancies}")
        return

    print(f"{count} módulos efetuaram o pouso com sucesso!")
    print(f"{len(rejected_list)} módulos foram transferidos para a fila de reavaliação prioritária.")


def start_landing_sequence():
    if len(landing_queue) == 0:
        print("Não há módulos em órbita!\n")
        return

    print("Organizando fila...\n")
    organize_landing()

    print("Verificando e liberando módulos para pouso...\n")
    validate_landing()

    print()

# Tomada de decisões do menu principal
def main():
    while True:
        show_main_menu()
        main_opt = get_option(3)

        match main_opt:
            case 0:
                print("\nEncerrando gerenciador...")
                break

            case 1:
                print()
                add_module_to_landing_queue()
                continue

            case 2:
                print()
                see_modules()
                continue

            case 3:
                print()
                start_landing_sequence()
                continue

            case _:
                continue


if __name__ == "__main__":
    main()
