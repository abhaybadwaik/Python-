def bank(l):
    for i in range(1, len(l)):
        for j in range(1, len(l[0])):
            bank = l[i][0]
            country = l[0][j]
            location = l[i][j]
            if location > 0:
                print(f"Customer name: {bank}")
                print(f"Country: {country}")
                print(f"Number of Locations: {location}")
                print("-------------------------------------------------------------")
l = [['CustomerName', 'Australia', 'China', 'India', 'South Korea'],['FORDBANK', 0, 2, 1, 0],['SBI BANK', 1, 2, 1, 1],['HDFC BANK',4,3,2,1]]
bank(l)