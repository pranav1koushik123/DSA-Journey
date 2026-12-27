#----Brute Force Approach--------#
def matrix_zeroes(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j]==0:
                #--Mark entire rows as -1--#
                for k in range(cols):
                    matrix[i][k]=-1
                #--Mark entire cols as -1--#
                for k in range(rows):
                    matrix[k][j]=-1
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j]==-1:
                matrix[i][j]=0
    return matrix
matrix = [[1,1,1],[1,0,1],[1,1,1]]
print(matrix_zeroes(matrix))
#--Time Complexity is O(m*n(m+n))
#--Space Coplexity is O(1) because here we are not using any extra Space..--#
#--Here -1 is a pointer if matrix contaisn negative number change the -1 to -infinity or any other element which is not present in the matrix..--#

#--Better Approach --#
#--In Brute force we are traversing the matrix multiple time to change mark the position it caused the more repeted work..--#
def matrix_zeroes(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    row=[0]*rows
    col=[0]*cols
    for i in range(rows):
        for j in range(cols):
            if matrix[i][j]==0:
                if row[i] != 1:
                    row[i]=1
                if col[j] != 1:
                    col[j]=1
    for i in range(rows):
        for j in range(cols):
            if row[i]==1 or col[j]==1:
                matrix[i][j]=0
    return matrix
    
matrix = [[1,1,1],[1,0,1],[1,1,1]]
print(matrix_zeroes(matrix))

#--Time complexity is O(m*n) reduce from O(m*n(m+n)) stopped doing unwanted traversal..--#
#--Space Complexity is O(m+n) extra space because we are 1d arrays for rows and cols to mark while traversing=--#

#---Optimal Approach --#
def matrix_zeroes(matrix):
    rows=len(matrix)
    cols=len(matrix[0])
    first_row=False
    first_col=False
    #--Check First row for Zeroes--#
    for i in range(cols):
        if matrix[0][i]==0:
            first_row=True
    #--Check First cols for Zeroes--#
    for j in range(rows):
        if matrix[0][j]==0:
            first_col=0

    #--Mark the rows and column..--#
    for i in range(1,rows):
        for j in range(1,cols):
            if matrix[i][j] == 0 :
                matrix[i][0]=0
                matrix[0][j]=0
    #--Mark the marked position row and columns
    for i in range(1,rows):
        for j in range(1,cols):
            if matrix[i][0]==0 or  matrix[0][j]==0 :
                matrix[i][j]=0 #--Current Position---#
    #--Handle the First Row
    if first_row:
        for i in range(cols):
            matrix[0][j]=0
    if first_col:
        for j in range(rows):
            matrix[i][0]=0
    return matrix

matrix=[[1,1,1],[1,0,1],[1,1,1]]
print(matrix_zeroes(matrix))

#---Time complexity is O(m*n)--#
#---Space Complexity is O(1) because here we are not using any extra space..
#---First we traver the First and Frist colum of the matrix
#---Then we traverse the matrix and mark the column and row with zeroes at the beginning and we do it to inner matrix
#--Then we change the marked entire row and column in to zeroes..--#
#--Then we check the first row and first column then make it zero..--#

