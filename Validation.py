def get_weight():
    while True:
        try:
            weight = int(input("Enter weight: "))
            if weight <= 0:
                print("Invalid weight")
            else:     
                return weight
        except ValueError:
            print("Invalid weight")


def parcel_price(weight):
    if weight > 0 and weight <= 5:
        price = 10.50
    elif weight > 5 and weight <=10:
        price = 13.50
    elif weight > 10:
        price = 22.75
    return price

def get_num_parcel():
        while True:
            try:
                num = int(input("How many parcels? "))
                if num <= 0:
                    print("Invalid number of parcels")
                else:     
                    return num
            except ValueError:
                print("Invalid number of parcels")

def main():
        total = 0
        num = get_num_parcel()
        
        for i in range(num):
            w = get_weight()
            price = parcel_price(w)
            total = total + price

        print("Total price: £",total)


main()