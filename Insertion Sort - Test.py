lista_teste = [6,4,7,9,3,1,2]

#Definindo o algoritmo Insertion Sort:

def insertion_sort(lista):
    #Basicamente, vamos pensar que o nosso algortimo subdivide a lista em 2 partes
    #uma sublista ordenada a esquerda correspondente ao item 0 da lista e o restante
    #da lista à direita é a lista desordenada. Então, basicamente, vamos pegar o elemento
    #que queremos inserir e comparar com a sublista ordenada para determinar sua posição.

    #Iniciamos o percurso em 1, considerando que o elemento na posição 0 faz parte da sublista ordenada.
    #A partir disso, começamos a percorrer a lista para fazer a comparação dos elementos de acordo com a chave
    for i in range(1, len(lista_teste)):

        #Elemento a ser inserido:
        key = lista_teste[i]
        #Elemento imediatamente anterior
        j = i - 1

        #Aqui, estamos analisando a sublista ordenada e deslocando os elementos maiores que a nossa key
        #para a sua direita e, posteriormente, inserindo o elemento na lista
        while j >= 0 and lista_teste[j] > key:
            lista_teste[j+1] = lista_teste[j] #Se o termo for maior, deslocamos ele para direita
            j -= 1 #Voltando o ponteiro para o termo imediatamente anterior
        
        #Inserindo o elemento na posição correta
        lista_teste[j+1] = key

    return lista_teste

lista_ordenada = print(insertion_sort(lista_teste))