work = [

    [2, 1, 0, 3],
    [1, -1, 2, 0],
    [0, 2, 1, 1],
    [3, 0, 4, 1]
]

def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    acummulative = 0
    for i in range(len(matrix)):
        menor = get_menor(matrix, (0, i))
        det_temp = determinant(menor)
        relative = matrix[0][i] * det_temp
        if i % 2 == 0:
            acummulative += relative
        else:
            acummulative -= relative
    return acummulative
            
def get_menor(matrix:list, position: tuple):
    x, y = position
    aux = [[0 for i in range(len(matrix) - 1)] for k in range(len(matrix)- 1)]
    for i in range(len(matrix)):
        for k in range(len(matrix)):
            if k < y:
                aux[i - 1][k] = matrix[i][k]
            if k > y:
                aux[i - 1][k - 1] = matrix[i][k]
    return aux
                
    
    
def main():
    print(determinant(work))
    
if __name__=="__main__":
    main()