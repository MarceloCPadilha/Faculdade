# 1126
from sqlalchemy import create_engine, Column, Integer, String, Float, func, inspect
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///labmaker.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

class Inventario(Base):
    __tablename__ = "inventario"

    id = Column(Integer, primary_key=True, autoincrement=True)
    equipamento = Column(String(50), nullable=False)
    quantidade = Column(Integer, nullable=False)
    valor = Column(Float, nullable=False)

def localizarEquipamento(nome):
    equipamento = session.query(Inventario).filter(
        func.lower(Inventario.equipamento) == nome.strip().lower()
    ).first()

    return equipamento

def insertEquipamento(equipamento, quantidade, valor):
    novoItem = Inventario(
        equipamento=equipamento,
        quantidade=quantidade,
        valor=valor
    )

    session.add(novoItem)
    session.commit()

    print("Equipamento {} cadastrado com sucesso!".format(equipamento))

def lerQuantidade(mensagem, permitir_zero=False """ Caso não especifique um valor diferente, a permição para zeros será presumida como falsa """):
    while True:
        try:
            quantidade = int(input(mensagem))

            if permitir_zero and quantidade < 0:
                print("A quantidade não pode ser negativa.")
            elif not permitir_zero and quantidade <= 0:
                print("A quantidade deve ser maior que zero.")
            else:
                return quantidade

        except ValueError:
            print("Digite uma quantidade em números inteiros.")
            print()

def lerValor():
    while True:
        try:
            valor = float(input("Valor unitário: ").replace(",", "."))

            if valor < 0:
                print("O valor não pode ser negativo.")
            else:
                return valor

        except ValueError:
            print("Digite um valor numérico válido.")

def cadastrar():
    print("\nCADASTRO DE EQUIPAMENTOS")
    print("Digite 'FIM' para encerrar o cadastro.")

    while True:
        equipamento = input("\nNome do equipamento: ").strip()

        if equipamento.upper() == "FIM":
            break

        if not equipamento:
            print("O nome do equipamento não pode ficar vazio.")
            continue

        if localizarEquipamento(equipamento):
            print("Esse equipamento já está cadastrado.")
            continue

        quantidade = lerQuantidade("Quantidade inicial: ", True)
        valor = lerValor()

        insertEquipamento(equipamento, quantidade, valor)

def listar():
    equipamentos = session.query(Inventario).all()

    if equipamentos:
        total_unidades = 0
        valor_inventario = 0

        print('\nLISTA DE EQUIPAMENTOS')

        for item in equipamentos:
            valor_total = item.quantidade * item.valor

            print('\nID: {}'.format(item.id))
            print('Equipamento: {}'.format(item.equipamento))
            print('Quantidade: {}'.format(item.quantidade))
            print('Valor unitário: R$ {:.2f}'.format(item.valor))
            print('Valor total: R$ {:.2f}'.format(valor_total))

            total_unidades += item.quantidade
            valor_inventario += valor_total

        print('\nTOTAL DO INVENTÁRIO')
        print('Total de unidades: {}'.format(total_unidades))
        print('Valor total: R$ {:.2f}'.format(valor_inventario))

    else:
        print('Nenhum equipamento encontrado.')

def emprestar():
    listar()

    nome = input("\nNome do equipamento a ser emprestado: ")
    equipamento = localizarEquipamento(nome)
    
    if equipamento:
        quantidade = lerQuantidade("Quantidade a ser emprestada: ")

        if quantidade > equipamento.quantidade:
            print("\nEmpréstimo não realizado!")
            print("Quantidade disponível: {} unidade(s).".format(equipamento.quantidade))
        else:
            equipamento.quantidade -= quantidade
            session.commit()

            print("\nEmpréstimo realizado com sucesso!")
            print("Equipamento: {}".format(equipamento.equipamento))
            print("Quantidade emprestada: {}".format(quantidade))
            print("Quantidade disponível: {}".format(equipamento.quantidade))

    else:
        print("Equipamento {} não encontrado.".format(nome))

def devolver():
    listar()

    nome = input("\nNome do equipamento a ser devolvido: ")
    equipamento = localizarEquipamento(nome)

    if equipamento:
        quantidade = lerQuantidade("Quantidade a ser devolvida: ")

        equipamento.quantidade += quantidade

        session.commit()

        print("\nDevolução realizada com sucesso!")
        print("Equipamento: {}".format(equipamento.equipamento))
        print("Quantidade devolvida: {}".format(quantidade))
        print("Quantidade disponível: {}".format(equipamento.quantidade))

    else:
        print("Equipamento {} não encontrado.".format(nome))

def excluir():
    listar()

    nome = input("\nNome do equipamento a ser excluído: ")
    equipamento = localizarEquipamento(nome)

    if equipamento:
        session.delete(equipamento)
        session.commit()

        print("Equipamento {} excluído com sucesso!".format(nome))
        input("'ENTER' para continuar.")

    else:
        print("Equipamento {} não encontrado.".format(nome))

def menu():
    print("\nEscolha uma opção:")
    print("1. Cadastrar equipamentos")
    print("2. Listar inventário")
    print("3. Registrar empréstimo")
    print("4. Registrar devolução")
    print("5. Excluir equipamento")
    print("6. Sair")

def main():
    while True:
        menu()

        escolha = input("Opção: ")

        if escolha == "1":
            cadastrar()

        elif escolha == "2":
            listar()
            input("'ENTER' para continuar.")

        elif escolha == "3":
            emprestar()

        elif escolha == "4":
            devolver()

        elif escolha == "5":
            excluir()

        elif escolha == "6":
            print("Encerrando o sistema.")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    tabela_existia = inspect(engine).has_table("inventario")
    Base.metadata.create_all(engine)

    if not tabela_existia:
        session.add(Inventario(equipamento="Notebook", quantidade=8, valor=3200.00))
        session.add(Inventario(equipamento="Multimetro", quantidade=15, valor=180.00))
        session.commit()

    main()
    session.close()