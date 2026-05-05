# SmartPark - UNDB 4.0 (Estrutura de Dados)

Protótipo computacional interativo em Python (terminal) para gestão inteligente de estacionamento, desenvolvido com foco em demonstrar o uso de Estruturas de Dados (principalmente dicionários/hash tables) para buscas e controle de acesso rápidos.

## Contexto do problema

Com o crescimento da comunidade acadêmica (alunos, professores e servidores), o controle visual do estacionamento tende a gerar:

- Congestionamentos e baixa eficiência no fluxo.
- Ocupação inadequada de vagas (ex.: estudante em vagas reservadas).
- Dificuldade em localizar veículos e obter a lotação real por setor.

O objetivo do SmartPark é organizar os dados de forma eficiente para viabilizar consultas rápidas e aplicar regras de acesso e lotação.

## Solução proposta

O SmartPark implementa uma modelagem simples, porém eficiente:

- Segmentação por áreas de estacionamento.
- Regras de acesso por perfil (RBAC simples).
- Trava de lotação por capacidade máxima.
- Busca instantânea por placa via rastreamento global.

## Funcionalidades

- Registrar entrada de veículo (com validação de permissão e capacidade).
- Registrar saída de veículo.
- Localizar veículo por placa.
- Gerar relatório de ocupação (ocupadas/livres por área).
- Contar veículos por cor (em todo o campus).
- Contar veículos por perfil (em todo o campus ou filtrando por área).

## Estruturas de dados e arquitetura

O núcleo do sistema está na classe `SmartPark` (arquivo [estacionamento.py](file:///c:/Users/Admin/Desktop/EstacionamentoUNDB/estacionamento.py)):

- `self.areas`: dicionário que descreve cada área, com capacidade, perfis permitidos e os veículos atualmente estacionados.
  - `veiculos` é outro dicionário no formato `placa -> {cor, perfil}`.
- `self.localizacao_global`: dicionário global no formato `placa -> nome_da_area`.

O rastreamento global é o ponto-chave para eficiência: em vez de procurar veículo “varrendo” todas as áreas, a localização é recuperada diretamente por placa.

### Complexidade (visão geral)

- Localizar veículo por placa: O(1) (via `localizacao_global`).
- Registrar saída: O(1) (remove do dicionário da área e do rastreamento global).
- Registrar entrada: O(1) (checagens e inserções em dicionários).
- Relatório de ocupação: O(A), onde A é o número de áreas.
- Contagens (por cor/perfil): O(V), onde V é o total de veículos estacionados.

## Regras do estacionamento (configuração atual)

Áreas, capacidades e perfis permitidos estão definidos no construtor `SmartPark.__init__`:

- **Interno Administrativo**
  - Capacidade: 50
  - Permitidos: Coordenador, Diretor
- **Externo dos Servidores**
  - Capacidade: 100
  - Permitidos: Professor, Funcionario
- **Entrada Principal**
  - Capacidade: 200
  - Permitidos: Estudante, Professor, Funcionario, Coordenador, Diretor

## Como executar

### Requisitos

- Python 3.x instalado.

### Execução

No diretório do projeto:

```bash
python estacionamento.py
```

O sistema abre um menu interativo no terminal com as opções de operação.

## Como usar (exemplos rápidos)

### Registrar entrada

1. Escolha `1 - Registrar Entrada de Veículo`.
2. Informe placa, cor, perfil e área desejada.
3. O sistema valida:
   - Se o veículo já está no campus.
   - Se a área existe.
   - Se o perfil tem permissão.
   - Se há vagas disponíveis.

### Localizar por placa

1. Escolha `3 - Localizar Veículo por Placa`.
2. Informe a placa para ver a área onde o veículo está estacionado.

### Relatório de ocupação

1. Escolha `4 - Relatório de Ocupação de Vagas`.
2. Veja ocupação e vagas livres por setor.

## Estrutura do projeto

- [estacionamento.py](file:///c:/Users/Admin/Desktop/EstacionamentoUNDB/estacionamento.py): implementação do sistema (classe `SmartPark`) e interface em terminal.
- `Python SmartPark_ Estrutura de Dados - Google Gemini.pdf`: roteiro de apresentação e justificativas do projeto (contexto, decisões e foco em estruturas de dados).

## Possíveis melhorias

- Persistência dos dados (arquivo/SQLite) para manter estado entre execuções.
- Validação mais rigorosa de placa e normalização de entradas (acentos, espaços, etc.).
- Registro de horário de entrada/saída e cálculo de permanência.
- Logs e relatórios exportáveis.
