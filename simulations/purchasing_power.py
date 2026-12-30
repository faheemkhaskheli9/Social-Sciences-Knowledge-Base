def real_ratio(nominal_growth, price_growth):
    if nominal_growth < -1 or price_growth <= -1: raise ValueError("invalid growth")
    return (1+nominal_growth)/(1+price_growth)
if __name__=="__main__":
    assert abs(real_ratio(.05,.10)-105/110)<1e-12
    print("illustrative real purchasing-power ratio",real_ratio(.05,.10))
