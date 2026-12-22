def sprial_matrix(matrix):
    row=len(matrix)
    cols=len(matrix[0])
    left=0
    right=cols-1
    bottom=row-1
    top=0
    result=[]
    while top<=bottom and left<=right:
        for i in range(left,right+1):
            result.append(matrix[top][i])
        top=top+1
        for j in range(top,bottom+1):
            result.append(matrix[j][right])
        right=right-1
        if top<=bottom:
            for k in range(right,left-1,-1):
                result.append(matrix[bottom][k])
            bottom=bottom-1
        if left<=right:
            for s in range(bottom,top-1,-1):
                result.append(matrix[s][left])
            left=left+1
    return result
matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(sprial_matrix(matrix))

#--Time Complexity is O(n^2) because we are traversing the entire matrix of 2d visting each and every elements..
#--Space compleity is alos o(m*n) space storing all elements inside the matrix--#
