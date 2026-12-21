def maxProfit(prices):
    n=len(prices)
    profit=0
    maxi_profit=0
    i=0
    for j in range(n):
        profit = prices[j]-prices[i]
        if profit > maxi_profit:
            maxi_profit=profit
        if profit < 0 :
            profit = 0 
            i=j
    return maxi_profit
    
prices=[7,1,5,3,6,4]
print(maxProfit(prices))
#--MaximProfit is 5 
#-Here we check the profit=S.P-C.P
#-WE use the two pointer + kadane's Algo..
#-i is shifted to j when profit becomes negative it mean Loss
#--why i=j means if the profit is negative then that is the right time to buy but not sell
#--Fist thought is i=i+1 on negative.. 
#--Intresting problem solved at First sight 
