class SmartPark:
    def __init__(self):
        # Definição das áreas, capacidades e regras de acesso
        self.areas = {
            "Interno Administrativo": {
                "capacidade": 50,
                "permitidos": ["Coordenador", "Diretor"],
                "veiculos": {} # placa: dados_veiculo
            },
            "Externo dos Servidores": {
                "capacidade": 100,
                "permitidos": ["Professor", "Funcionario"],
                "veiculos": {}
            },
            "Entrada Principal": {
                "capacidade": 200,
                "permitidos": ["Estudante", "Professor", "Funcionario", "Coordenador", "Diretor"],
                "veiculos": {}
            }
        }
        
        # Dicionário global para busca O(1)
        self.localizacao_global = {}

    def registrar_entrada(self, placa, cor, perfil, area_desejada):
        if placa in self.localizacao_global:
            return f"\n[ERRO] Veículo {placa} já está estacionado na área '{self.localizacao_global[placa]}'."

        area = self.areas.get(area_desejada)
        if not area:
            return "\n[ERRO] Área de estacionamento inexistente. Verifique o nome digitado."

        if perfil not in area["permitidos"]:
            return f"\n[ACESSO NEGADO] O perfil '{perfil}' não tem permissão para a área '{area_desejada}'."

        if len(area["veiculos"]) >= area["capacidade"]:
            return f"\n[LOTADO] Não há vagas disponíveis na área '{area_desejada}'."

        self.areas[area_desejada]["veiculos"][placa] = {"cor": cor, "perfil": perfil}
        self.localizacao_global[placa] = area_desejada
        
        return f"\n[SUCESSO] Veículo {placa} estacionado em '{area_desejada}'."

    def registrar_saida(self, placa):
        if placa not in self.localizacao_global:
            return f"\n[ERRO] Veículo {placa} não encontrado no campus."
        
        area_nome = self.localizacao_global[placa]
        del self.areas[area_nome]["veiculos"][placa]
        del self.localizacao_global[placa]
        
        return f"\n[SUCESSO] Veículo {placa} saiu do campus."

    def localizar_veiculo(self, placa):
        if placa in self.localizacao_global:
            area = self.localizacao_global[placa]
            return f"\n[BUSCA] O veículo {placa} está na área: {area}."
        return f"\n[BUSCA] Veículo {placa} não está no campus."

    def relatorio_ocupacao(self):
        relatorio = "\n--- RELATÓRIO DE OCUPAÇÃO ---"
        for nome, dados in self.areas.items():
            ocupadas = len(dados["veiculos"])
            livres = dados["capacidade"] - ocupadas
            relatorio += f"\n{nome}: {ocupadas} ocupadas | {livres} livres | Total: {dados['capacidade']}"
        return relatorio + "\n-----------------------------"

    def contar_por_cor(self, cor_buscada):
        total = sum(
            1 for area in self.areas.values()
            for veiculo in area["veiculos"].values()
            if veiculo["cor"].lower() == cor_buscada.lower()
        )
        return f"\n[CONTAGEM] Existem {total} veículo(s) da cor '{cor_buscada}' no campus."

    def contar_por_perfil(self, perfil_buscado, area_especifica=None):
        total = 0
        areas_para_buscar = [self.areas[area_especifica]] if area_especifica and area_especifica in self.areas else self.areas.values()
        
        for area in areas_para_buscar:
            for veiculo in area["veiculos"].values():
                if veiculo["perfil"].lower() == perfil_buscado.lower():
                    total += 1
        
        local = area_especifica if area_especifica and area_especifica in self.areas else "todo o campus"
        return f"\n[CONTAGEM] Existem {total} veículo(s) do perfil '{perfil_buscado}' em {local}."

# ==========================================
# INTERFACE NO TERMINAL
# ==========================================
def iniciar_terminal():
    sistema = SmartPark()
    
    while True:
        print("\n" + "="*35)
        print("🚗 SISTEMA SMARTPARK - UNDB 4.0")
        print("="*35)
        print("1 - Registrar Entrada de Veículo")
        print("2 - Registrar Saída de Veículo")
        print("3 - Localizar Veículo por Placa")
        print("4 - Relatório de Ocupação de Vagas")
        print("5 - Contar Veículos por Cor")
        print("6 - Contar Veículos por Perfil")
        print("0 - Sair")
        print("="*35)
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            placa = input("Digite a placa (Ex: ABC-1234): ").upper()
            cor = input("Digite a cor (Ex: Vermelho): ")
            print("Perfis válidos: Estudante, Professor, Funcionario, Coordenador, Diretor")
            perfil = input("Digite o perfil: ").capitalize()
            print("Áreas válidas: Interno Administrativo, Externo dos Servidores, Entrada Principal")
            area = input("Digite a área desejada: ")
            print(sistema.registrar_entrada(placa, cor, perfil, area))
            
        elif opcao == '2':
            placa = input("Digite a placa do veículo para saída: ").upper()
            print(sistema.registrar_saida(placa))
            
        elif opcao == '3':
            placa = input("Digite a placa do veículo que deseja buscar: ").upper()
            print(sistema.localizar_veiculo(placa))
            
        elif opcao == '4':
            print(sistema.relatorio_ocupacao())
            
        elif opcao == '5':
            cor = input("Digite a cor que deseja contar: ")
            print(sistema.contar_por_cor(cor))
            
        elif opcao == '6':
            print("Perfis válidos: Estudante, Professor, Funcionario, Coordenador, Diretor")
            perfil = input("Digite o perfil que deseja contar: ").capitalize()
            area = input("Deseja filtrar por área? (Digite o nome da área ou deixe em branco para todo o campus): ")
            print(sistema.contar_por_perfil(perfil, area if area else None))
            
        elif opcao == '0':
            print("\nEncerrando o sistema SmartPark... Até logo!")
            break
            
        else:
            print("\n[ERRO] Opção inválida! Tente novamente.")

if __name__ == "__main__":
    iniciar_terminal()