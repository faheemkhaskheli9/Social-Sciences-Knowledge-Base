from math import isfinite
def gini(incomes):
    values=sorted(incomes)
    if not values or any(not isfinite(x) or x<0 for x in values) or sum(values)<=0:
        raise ValueError("need finite nonnegative incomes with positive total")
    n=len(values)
    return sum((2*i-n-1)*x for i,x in enumerate(values,1))/(n*sum(values))
if __name__=="__main__":
    assert gini([2]*4)==0
    assert gini([1,1,1,5])==.375
    assert gini([2,2,2,10])==.375
    print("scenario,gini")
    print(f"equal,{gini([2]*4)}")
    print(f"unequal,{gini([1,1,1,5])}")
