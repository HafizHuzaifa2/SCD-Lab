class Location:
    def __init__(self, id, product_id, city, province, country, demand):
        self.id = id
        self.product_id = product_id
        self.city = city
        self.province = province
        self.country = country
        self.demand = demand

    def getTopCities(self):
        print("City:", self.city)

    def getDemandTrend(self):
        print("Demand in", self.city, "is", self.demand)


location1 = Location(
    1, 1, "Karachi", "Sindh", "Pakistan", 500
)
location1.getTopCities()
location1.getDemandTrend()