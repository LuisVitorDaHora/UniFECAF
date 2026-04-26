from abc import ABC, abstractmethod

# Superclasse abstrata
class Imovel(ABC):
    def __init__(self, tipo):
        self.tipo = tipo

    @abstractmethod
    def calcular_aluguel(self):
        pass

# Subclasses
class Apartamento(Imovel):
    def __init__(self, quartos, garagem, tem_criancas):
        super().__init__("Apartamento")
        self.quartos = quartos
        self.garagem = garagem
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        valor = 700.00
        if self.quartos == 2:
            valor += 200.00
        if self.garagem:
            valor += 300.00
        
        # Regra de desconto: 5% se não tiver crianças
        if not self.tem_criancas:
            valor -= (valor * 0.05)
            
        return float(valor)

class Casa(Imovel):
    def __init__(self, quartos, garagem):
        super().__init__("Casa")
        self.quartos = quartos
        self.garagem = garagem

    def calcular_aluguel(self):
        valor = 900.00
        if self.quartos == 2:
            valor += 250.00
        if self.garagem:
            valor += 300.00
        return float(valor)

class Estudio(Imovel):
    def __init__(self, vagas_garagem):
        super().__init__("Estúdio")
        self.vagas_garagem = vagas_garagem

    def calcular_aluguel(self):
        valor = 1200.00
        if self.vagas_garagem >= 2:
            valor += 250.00 # Pacote de 2 vagas
            vagas_extras = self.vagas_garagem - 2
            if vagas_extras > 0:
                valor += (vagas_extras * 60.00)
        elif self.vagas_garagem == 1:
            valor += 125.00 
            
        return float(valor)

# Classe Gerenciadora do Orçamento
class Orcamento:
    VALOR_CONTRATO = 2000.00

    def __init__(self, imovel, parcelas_contrato):
        self.imovel = imovel
        self.parcelas_contrato = min(max(parcelas_contrato, 1), 5) # Limita entre 1 e 5

    def exibir_orcamento(self):
        aluguel = self.imovel.calcular_aluguel()
        valor_parcela_contrato = self.VALOR_CONTRATO / self.parcelas_contrato

        print(f"\n--- RESUMO DO ORÇAMENTO: {self.imovel.tipo.upper()} ---")
        print("Mês | Aluguel (R$) | Parcela Contrato (R$) | Total do Mês (R$)")
        print("-" * 65)
        
        for mes in range(1, 13):
            # A parcela do contrato só é cobrada nos meses em que há parcelamento ativo
            parcela_atual = valor_parcela_contrato if mes <= self.parcelas_contrato else 0.00
            total_mes = aluguel + parcela_atual
            
            # Imprime os valores alinhados no terminal
            print(f"{mes:02d}  | R$ {aluguel:<10.2f} | R$ {parcela_atual:<19.2f} | R$ {total_mes:.2f}")
            
        print("-" * 65 + "\n")

# Interface via Terminal (Main)
def main():
    print("=== Sistema de Orçamentos Imobiliária R.M ===")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    
    tipo_opcao = input("Selecione o tipo de imóvel (1/2/3): ")
    
    imovel = None
    
    if tipo_opcao == '1':
        qts = int(input("Número de quartos (1 ou 2): "))
        garagem = input("Incluir garagem? (S/N): ").strip().upper() == 'S'
        criancas = input("Possui crianças? (S/N): ").strip().upper() == 'S'
        imovel = Apartamento(qts, garagem, criancas)
        
    elif tipo_opcao == '2':
        qts = int(input("Número de quartos (1 ou 2): "))
        garagem = input("Incluir garagem? (S/N): ").strip().upper() == 'S'
        imovel = Casa(qts, garagem)
        
    elif tipo_opcao == '3':
        vagas = int(input("Número de vagas de garagem (0, 2, 3, etc): "))
        imovel = Estudio(vagas)
        
    else:
        print("Opção inválida.")
        return

    parcelas = int(input("Dividir contrato (R$ 2.000,00) em quantas vezes? (1 a 5): "))
    
    # Executa lógica principal
    orcamento = Orcamento(imovel, parcelas)
    orcamento.exibir_orcamento()

if __name__ == "__main__":
    main()