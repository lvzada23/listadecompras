lista_compras = []
def mostrarmenu():
    print('=== lista de compras ===')
    print('1. adicionar item')
    print('2. remover item')
    print('3. ver lista')
    print('4. sair')
   
    
def adicionar_item():
    item = input('Digite o nome do item para adicionar: ')
    lista_compras.append(item)
    print(f'Item "{item}" adicionado à lista.')
    
    
def remover_item():
    item = input('Digite o nome do item para remover: ')
    if item in lista_compras:
        lista_compras.remove(item)
        print(f'Item "{item}" removido da lista.')
    else:
        print(f'Item "{item}" não encontrado na lista.')
        
        
def ver_lista():    
    if lista_compras:
        print('Itens na lista de compras:')
        for item in lista_compras:
            print(f'- {item}')
    else:
        print('A lista de compras está vazia.')
        
        
while True:
    mostrarmenu()
    escolha = input('Escolha uma opção (1-4): ')
    
    if escolha == '1':
        adicionar_item()
    elif escolha == '2':
        remover_item()
    elif escolha == '3':
        ver_lista()
    elif escolha == '4':
        print('Saindo da lista de compras. Até mais!')
        break
    else:
        print('Opção inválida. Tente novamente.')
    print()  # Linha em branco para melhor legibilidade