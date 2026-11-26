# 1112
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, declarative_base
DATABASE_URL = "sqlite:///produtos.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind = engine)
session = Session()
Base = declarative_base()

class Produto(Base):
    __tablename__ = 'produto'
    id = Column(Integer, primary_key = True, autoincrement = True)
    descricao = Column(String(100), nullable = False)
    quantidade = Column(Integer, nullable = False)
    valor = Column(Float, nullable = False)


def insert_Produto(descricao, quantidade, valor):
    new_Produto = Produto(descricao = descricao, quantidade = quantidade, valor = valor)
    session.add(new_Produto)
    session.commit()
    print('Produto {} adicionado com sucesso!'.format(descricao))


def update_Produto(descricao):
    produto = session.query(Produto).filter_by(descricao = descricao).first()
    if produto:
        print('Pressione Enter para manter o valor atual.')
        new_descricao = input('Nova descrição [{}]: '.format(produto.descricao))
        new_quantidade = input('Nova quantidade [{}]: '.format(produto.quantidade))
        new_valor = input('Novo valor [{}]: '.format(produto.valor))
        if new_descricao.strip():
            produto.descricao = new_descricao
        if new_quantidade.strip():
            try:
                produto.quantidade = int(new_quantidade)
            except ValueError:
                print('Quantidade inválida. Mantendo valor anterior.')
        if new_valor.strip():
            try:
                produto.valor = float(new_valor.replace(',', '.'))
            except ValueError:
                print('Valor inválido. Mantendo valor anterior.')
        session.commit()
        print('Produto atualizado com sucesso!')
    else:
        print('Produto {} não encontrado.'.format(descricao))


def update_Produto_id(id):
    produto = session.query(Produto).filter_by(id = id).first()
    if produto:
        print('Pressione Enter para manter o valor atual.')
        new_descricao = input('Nova descrição [{}]: '.format(produto.descricao))
        new_quantidade = input('Nova quantidade [{}]: '.format(produto.quantidade))
        new_valor = input('Novo valor [{}]: '.format(produto.valor))
        if new_descricao.strip():
            produto.descricao = new_descricao
        if new_quantidade.strip():
            try:
                produto.quantidade = int(new_quantidade)
            except ValueError:
                print('Quantidade inválida. Mantendo valor anterior.')
        if new_valor.strip():
            try:
                produto.valor = float(new_valor.replace(',', '.'))
            except ValueError:
                print('Valor inválido. Mantendo valor anterior.')
        session.commit()
        print('Produto atualizado com sucesso!')
    else:
        print('Produto com ID {} não encontrado.'.format(id))


def delete_Produto(descricao):
    produto = session.query(Produto).filter_by(descricao = descricao).first()

    if produto:
        session.delete(produto)
        session.commit()
        print('Produto {} deletado com sucesso.'.format(descricao))
    else:
        print('Produto {} não encontrado.'.format(descricao))


def delete_Produto_id(id):
    produto = session.query(Produto).filter_by(id = id).first()
    if produto:
        session.delete(produto)
        session.commit()
        print('Produto com ID {} deletado com sucesso.'.format(id))
    else:
        print('Produto com ID {} não encontrado.'.format(id))


def list_Produtos():
    all_Produtos = session.query(Produto).all()
    if all_Produtos:
        print('\n{:<5} {:<30} {:<15} {:<15}'.format('ID', 'Descrição', 'Quantidade', 'Valor'))
        for produto in all_Produtos:
            print('{:<5} {:<30} {:<15} R$ {:<12.2f}'.format(produto.id, produto.descricao, produto.quantidade, produto.valor))
    else:
        print('Nenhum produto encontrado.')


def main():
    while True:
        print('\nEscolha uma opção:')
        print('1. Adicionar produto')
        print('2. Atualizar produto por descrição')
        print('3. Deletar produto por descrição')
        print('4. Listar produtos')
        print('5. Atualizar produto por ID')
        print('6. Deletar produto por ID')
        print('7. Sair')

        choice = input('Opção: ')

        if choice == '1':
            descricao = input('Descrição do produto: ')
            while True:
                try:
                    quantidade = int(input('Quantidade: '))
                    break
                except ValueError:
                    print('Digite uma quantidade em números inteiros.')

            while True:
                try:
                    valor = float(input('Valor: ').replace(',', '.'))
                    break
                except ValueError:
                    print('Digite um valor numérico válido.')
            
            insert_Produto(descricao, quantidade, valor)
        elif choice == '2':
            list_Produtos()
            descricao = input('Descrição do produto a ser atualizado: ')
            update_Produto(descricao)
        elif choice == '3':
            list_Produtos()
            descricao = input('Descrição do produto a ser deletado: ')
            delete_Produto(descricao)
        elif choice == '4':
            list_Produtos()
            input('[Enter] Continua!')
        elif choice == '5':
            list_Produtos()
            try:
                id = int(input('ID do produto para atualizar: '))
                update_Produto_id(id)
            except ValueError:
                print('Digite um ID válido.')
        elif choice == '6':
            list_Produtos()
            try:
                id = int(input('ID do produto a ser deletado: '))
                delete_Produto_id(id)
            except ValueError:
                print('Digite um ID válido.')
        elif choice == '7':
            print('Saindo...')
            break
        else:
            print('Opção inválida. Tente novamente.')


if __name__ == '__main__':
    Base.metadata.create_all(engine)
    main()
    session.close()
