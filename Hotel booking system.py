

def get_region():
    regions = ('North Wales', 'South Wales', 'North East', 'North West', 'Yorkshire and The Humber',
               'East Midlands', 'West Midlands', 'East of England', 'London', 'South East', 
               'South West', 'Northern Ireland', 'Scotland')
   
    flag = True

    while flag:
        print("Please choose a region: ")
        for index,region in enumerate(regions, start=1):
            print(f"{index} : {region}")
        
        userRegion = input('Enter the number of the region you wish to select: ')
        
        
        try:
            userRegion = int(userRegion)
            
            if userRegion <= 0 or userRegion > len(regions):
                print("-"*16)
                print("Sorry you did not enter a valid option. Please try again.")     
            else:

                region = regions[int(userRegion) - 1]
                return region
        except ValueError:
            print("-"*16)
            print("Sorry you did not enter a number. Please try again.")



def get_weight():
    flag = True

    while flag:
        weight = (input("Weight KG:"))
        try:
            weight = float(weight)

            if weight <= 0:
                print("Sorry, you did not enter a valid weight. Please try again.")
                flag = True
            else:
                return weight
        except  ValueError:
            print("Sorry, you did not enter a number. Please try again.")
            
        
                
      
def get_num_parcels():
    flag = True

    while flag:
        print("Please enter the number of parcels to be collected/delivered.")
        parcels = input("Number of parcels:")
        try:
            parcels = int(parcels)
            if parcels <= 0:
                print("Sorry, you did not enter a valid number of parcels. Please try again.")
            else:
                return parcels
        except ValueError:
            print("Sorry, you did not enter a number")
       

def parcel_price(weight):

    if weight <= 6:
        price = 10.50
    elif weight <=10:
        price = 13.50
    else:
        price = 22.75
    return float(price)

def calc_additional_charge(collect, deliver):
    
    if collect == "Northern Ireland" or deliver == "Northern Ireland":
        additionalCharge = 0.10
    else:
        additionalCharge = 0
    
    return additionalCharge

def main():
    
    parcelPrices = []
    parcelWeights = []

    print("\n" + "-"*40)
    print('Where will the parcel be collected from?')
    collectRegion = get_region()

    print("-------------")
    print('Where will the parcel be delivered to?')
    deliverRegion = get_region()

    additionalChargeValue = calc_additional_charge(collectRegion, deliverRegion)

    numParcels = get_num_parcels()

    for i in range(numParcels):
        print('Please enter the weight for parcel number', i + 1)
        weight = get_weight()

        parcelWeights.append(weight)

        price = parcel_price(weight)
        
        parcelPrices.append(price)

        subTotal = sum(parcelPrices)
        
        additionalCharge = subTotal * additionalChargeValue
        finalTotal = subTotal + additionalCharge
    
  
    print("--------Order Summary--------")
    print("Collection Region:", collectRegion)
    print("Delivery Region:", deliverRegion)
    print("Parcel Weight Summary (KGs):", parcelWeights)
    print("Parcel Prices Summary:", parcelPrices)
    print("Subtotal: £{:.2f}".format(subTotal)) 
    print("Additional Charge: £{:.2f}".format(additionalCharge))
    print("Final Order Total: £{:.2f}".format(finalTotal))

main()