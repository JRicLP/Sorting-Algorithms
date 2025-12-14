lista_teste = [6,4,7,9,3,1,2]

#Definindo o Quick Sort:

def quick_sort(lista):

    n = len(lista)

    #Avaliando o caso trivial
    if n <= 1:
        return lista
    else:
        #Capturando o pivô (definido como o termo inicial, nesse caso):
        pivo = lista[0]
        #Fazendo as partições (Lista esquerda com elementos menores e Lista direita com elementos maiores)
        esquerda = [i for i in lista [1:] if i <= pivo] #Lista com os elementos menores que o pivo
        direita = [i for i in lista [1:] if i > pivo] #Lista com os elementos maiores que o pivo

    #Retornamos a nossa lista ordenada, sendo esta uma união das listas esquerda + pivo + direita
    return quick_sort(esquerda) + [pivo] + quick_sort(direita)

lista_ordenada = print(quick_sort(lista_teste))
