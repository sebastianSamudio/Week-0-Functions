def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = porcent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(dollar_convert):
    return float(dollar_convert.replace('$', ''))

def porcent_to_float(porcent_convert):
    
     return float(porcent_convert.replace('%', ''))/100

main()
