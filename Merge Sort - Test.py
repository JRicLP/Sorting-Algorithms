lista_teste = [6,4,7,9,3,1,2]

#Definindo o Merge Sort:

#Função para dividir a lista principal em sublistas de forma recursiva
def merge_sort(lista):

    n =  len(lista)

    #Primeiramente, vamos para o caso trivial, que seria uma lista com apenas um elemento:
    if n <= 1:
        return lista
    
    #Agora, partiremos para o processo de divisão das listas
    meio = n // 2 #Encontramos o meio da lista aqui
    #Divisões recursivas:
    esquerda = merge_sort(lista[:meio]) #Subdivisão à esquerda
    direita = merge_sort(lista[meio:]) #Subdivisão à direita

    #Retornamos a união das sublistas de forma ordenada
    return merge(esquerda, direita)

#Agora, partiremos para a parte de união e ordenação das nossas listas que foram divididas
def merge(esquerda, direita):

    lista_ordenada = []
    i = 0 #Ponteiro da sublista da esquerda
    j = 0 #Ponteiro da sublista da direita

    #Comparando os elementos e adicionando-os a lista ordenada:
    while i < len(esquerda) and j < len(direita):
        #Basicamente, comparamos os elementos termo a termo de cada sublista, adicionamos o menor entre eles
        #e avançamos o ponteiro da respectiva sublista
        if esquerda[i] < direita[j]:
            lista_ordenada.append(esquerda[i])
            i += 1
        else:
            lista_ordenada.append(direita[j])
            j += 1

    #Aqui, estamos adicionando o restante dos elementos (caso tenham sobrado) das sublistas:
    lista_ordenada.extend(esquerda[i:])
    lista_ordenada.extend(direita[j:])

    return lista_ordenada

lista_pronta = print(merge_sort(lista_teste))

    


