def get_ipo_price(company):
    print("action : gettong ipo price")
    return 200

def get_eps(company):
    print("Action : getting EPS")
    return 10

def calculate_pe(price,eps):
    print("action : calculating P/e ration")
    return price/eps

def ipo_agent(company):
    print("user want to calculate P/E ratio")
    price = get_ipo_price(company)
    print("observation-price",price)
    eps = get_eps(company)
    print("observation  - eps",eps)
    pe = calculate_pe(price,eps)
    print("final P/E ratio is : ",pe)


ipo_agent("ABC_Company")