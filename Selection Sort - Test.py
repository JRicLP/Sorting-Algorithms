lista_teste = [6,4,7,9,3,1,2]

#Definindo o Selection Sort:

def selection_sort(lista):
     
    n = len(lista)

    #A partir daqui, iremos percorrer toda a lista (elemento a elemento):
    for i in range(n):
        #Supomos que o menor item da lista está na posição inicial, essa é a sublista ordenada
        min_value = i

        #Agora, iremos realizar as comparações com o restante da lista para ver se encontramos algum
        #elemento menor que o nosso elemento inicial, ou seja, o elemento que supomos ser o menor
        for j in range(i+1, n):
            #Iniciamos a nossa busca no elemento imediatamente posterior
            #Comparamos os elementos
            if lista_teste[j] < lista_teste[min_value]:
                min_value = j #Atualizando o menor valor

        #Depois de percorrer a lista e fazer as comparações, estamos com o menor elemento da lista, desse modo
        #basta deslocar ele para a posição inicial (i) e continuarmos o processo com os elementos posteriores
        lista_teste[min_value], lista_teste[i] = lista_teste[i], lista_teste[min_value]

    return lista_teste

lista_ordenda = print(selection_sort(lista_teste))