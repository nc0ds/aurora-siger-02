# Aurora Siger - Atividade 2

**Integrantes do grupo:**

- Nathan Caio da Silva - RM 568750
- Gabrielly Drosda da Silva - RM 571793
- Eduardo Alves da Silva - RM 568601

## Pré-requisitos

- Python 3.x

## Como executar

Após clonar o repositório, apenas rode o comando `python3 main.py` para executar o script.

## Resultado esperado

Ao executar, será exibido um programa de gerenciamento de pouso de módulos, onde haverá as seguintes funcionalidades:

- Cadastro de módulos presentes em órbita
- Busca por módulos presentes nas diferentes filas e listas:
  - Busca por ordem a partir de um parâmetro escolhido:
    - Sem filtro (retornando a lista original, sem processamento de ordenação)
    - Nível de prioridade (definido pelo tipo do módulo cadastrado)
    - Nível de combustível
    - Massa
    - Nível de criticidade
    - Horário de chegada na órbita
  - Mostra em ordem:
    - Crescente
    - Decrescente
- Realiza sequência de pouso:
  - Organiza a fila da órbita por ordem de prioridade e horário de chegada
  - Verifica disponibilidade de vagas
    - Máximo de 10 vagas
  - Verifica o nível de combustível dos módulos e prioriza o pouso dos que estão abaixo do nível seguro
  - Aloca a quantidade de módulos nas vagas disponíveis e os módulos restantes em uma fila de prioridade especial em relação aos módulos que chegarem posteriormente

**Observação:** Relatório gerado com Google Colab.
