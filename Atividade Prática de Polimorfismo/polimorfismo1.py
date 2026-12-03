class Pagamento:
    def __init__(self, valor):
        self.valor = valor

    def processarPagamento(self):
        pass


class Pix(Pagamento):
    def processarPagamento(self):
        print("Processando pagamento via PIX")


class Cartao(Pagamento):
    def processarPagamento(self):
        print("Processando pagamento via Cartão")


class Boleto(Pagamento):
    def processarPagamento(self):
        print("Processando pagamento via Boleto")


# Objetos
pagamento1 = Pix(100)
pagamento2 = Cartao(250)
pagamento3 = Boleto(300)


# Executando o mesmo método para objetos diferentes
pagamento1.processarPagamento()
pagamento2.processarPagamento()
pagamento3.processarPagamento()