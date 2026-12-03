class Funcionario:
    def __init__(self, nome, salarioBase):
        self.nome = nome
        self.salarioBase = salarioBase

    def calcularSalario(self):
        pass


class FuncionarioCLT(Funcionario):
    def calcularSalario(self):
        return f"{self.salarioBase * 1.10:.2f}"


funcionario1 = FuncionarioCLT("Ana", 3000)

print(funcionario1.calcularSalario())