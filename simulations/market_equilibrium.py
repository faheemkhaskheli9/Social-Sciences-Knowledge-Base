def equilibrium(demand_intercept=100,supply_intercept=20,demand_slope=2,supply_slope=2):
    if demand_slope<=0 or supply_slope<=0: raise ValueError("positive slopes required")
    p=(demand_intercept-supply_intercept)/(demand_slope+supply_slope)
    q=supply_intercept+supply_slope*p
    if min(p,q)<0: raise ValueError("interior nonnegative equilibrium absent")
    return p,q
if __name__=="__main__":
    assert equilibrium()==(20,60)
    print("synthetic price and quantity", equilibrium())
