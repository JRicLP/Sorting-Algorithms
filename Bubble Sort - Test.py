lista_teste = [6,4,7,9,3,1,2]

#Definindo o algoritmo Bubble Sort:

def bubble_sort(lista):
    list_size = len(lista)

    #Loop responsável por percorrer a lista
    for i in range(list_size):
        
        #Flag para verificar a troca
        trade = False
        
        #Esse loop é o responsável por fazer a verificação dos elementos e realizar as trocas, se necessário,
        #entre eles. Ele vai até (list_size - 1 - i) pois os últimos elementos já estarão ordenados e também
        #para evitar que façamos um acesso indevido de memória com [j+1]
        for j in range (0, list_size - i - 1):

            #Comparando os elementos:
            if lista_teste[j] > lista_teste[j + 1]:
                #Realizando a troca
                lista_teste[j], lista_teste [j + 1] = lista_teste[j + 1], lista_teste[j]
                trade = True
            
        #Verificando se houve troca:
        if not trade:
            #Parando o algoritmo, caso não haja trocas (lista já ordenada)
            break
    
    return lista_teste

lista_ordenada = print(bubble_sort(lista_teste))
