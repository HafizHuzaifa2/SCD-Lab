class Product:
    def __init__(self, id, name, category, price, description):
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.description = description

    def getSalesData(self):
        print("Getting sales data for", self.name)

    def getReviews(self):
        print("Getting reviews for", self.name)

    def getPriceTrend(self):
        print("Showing price trend for", self.name)


product1 = Product(
    1, "Smartphone", "Electronics", 50000, "Android phone"
)
product1.getPriceTrend()