from statistics import mean
def compare():
    # No within-group treatment effect; different group composition.
    rows=[(0,0,10)]*90+[(1,0,10)]*10+[(0,1,20)]*10+[(1,1,20)]*90
    crude=mean(y for a,g,y in rows if a)-mean(y for a,g,y in rows if not a)
    adjusted=mean(mean(y for a,g,y in rows if a and g==s)-mean(y for a,g,y in rows if not a and g==s) for s in [0,1])
    return crude, adjusted
if __name__=="__main__":
    assert compare()==(8,0)
    print("crude vs equally stratified differences",compare())
