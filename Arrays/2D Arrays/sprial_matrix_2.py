def spiral_matrix_2(n):
    matrix=[[0]*n for _ in range(n)]
    rows=len(matrix)
    cols=len(matrix[0])
    left=0
    top=0
    right=cols-1
    bottom=rows-1
    u=1
    while top<=bottom and left <= right and u<=(n*n):
        for i in range(left,right+1):
            matrix[top][i]=u
            u=u+1
        top += 1
        for j in range(top,bottom+1):
            matrix[j][right]=u
            u=u+1
        right=right-1
        for s in range(right,left-1,-1):
            matrix[bottom][s]=u
            u=u+1
        bottom=bottom-1
        for h in range(bottom,top-1,-1):
            matrix[h][left]=u
            u=u+1
        left=left+1
    return matrix
n=3
print(spiral_matrix_2(n))