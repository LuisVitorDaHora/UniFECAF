A aplicação foi construída baseada nos pilares da Orientação a Objetos. Foi criada uma superclasse abstrata Imovel que define o comportamento padrão. A partir dela, derivam-se três subclasses: Apartamento, Casa e Estudio, aplicando o conceito de Herança e Polimorfismo. Cada subclasse possui sua própria implementação do método calcular_aluguel(), isolando as regras de negócio específicas (como os descontos para apartamentos sem crianças e a lógica de vagas do estúdio). Uma classe gerenciadora Orcamento recebe um imóvel.

Fluxograma: 

1. Entrada de Dados: Selecionar Tipo de Imóvel (Apartamento, Casa, Estúdio).

2. Decisão: Qual o tipo escolhido?

    - Se Apartamento: Perguntar nº de quartos, garagem (S/N) e se tem crianças (S/N).

    - Se Casa: Perguntar nº de quartos e garagem (S/N).

    - Se Estúdio: Perguntar nº de vagas de garagem.

3. Processamento: Calcular subtotal do aluguel baseado nos inputs.

4. Entrada de Dados: Quantidade de parcelas do contrato (1 a 5).

5. Processamento: Dividir taxa de R$ 2000,00 pelo nº de parcelas.

6. Saída: Exibir orçamento mensal no terminal.