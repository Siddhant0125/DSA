def generate(numRows):
    if numRows == 1:
        return [[1]]
    if numRows == 2:
        return [[1],[1,1]]
    else:
        Output= [[1],[1,1]]
        for i in range(2,numRows):
            temp = [1]
            for j in range(1,i):
                temp.append(Output[i-1][j-1]+Output[i-1][j])
            temp.append(1)
            Output.append(temp) 
        return Output

n=int(input())
print(generate(n))