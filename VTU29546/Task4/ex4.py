Min,Max=-1000,1000
def minmax(depth,nodeindex,mmplay,values,alpha,beta):
    if depth==3:
        return values[nodeindex]
    if mmplay:
        best=Min
        for i in range(0,2):
            val=minmax(depth+1,nodeindex*2+i,False,values,alpha,beta)
            best=max(best,val)
            alpha=max(alpha,best)
            if beta<alpha:
                break
        return best
    else:
        best=Max
        for i in range(0,2):
            val=minmax(depth+1,nodeindex*2+i,True,values,alpha,beta)
            best=min(best,val)
            beta=min(beta,best)
            if beta<alpha:
                break
        return best
if __name__=="__main__":
    values=[3,5,6,9,1,2,0,-1]
    print("the optimal value is : ",minmax(0,0,True,values,Min,Max))
