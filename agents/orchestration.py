import ollama
def get_ipo_price(company:str):
    return 200.0

def get_eps(company:str):
    return 10.0

def calculate_pe_ratio(price:float,eps:float):
    if(eps==0):
        return f"eps and price is not a number"
    return price/eps

def orchestration(company:str):
    print("\n step 1:Gettinbg ipo price")
    price = get_ipo_price(company)
    print("IPO Price: ",price)

    print("\n step 2: Getting EPS")
    eps = get_eps(company)
    print("EPS: ",eps)

    print("\n step 3 calculating P/E ratio ")
    ration = calculate_pe_ratio(price,eps)
    print("P/E ratio: ",ration)

    return price,eps,ration

if __name__ == "__main__":

    company = "ABC Company"

    price, eps, pe_ratio = orchestration(company)