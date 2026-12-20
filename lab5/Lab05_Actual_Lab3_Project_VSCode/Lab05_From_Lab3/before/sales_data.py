class SalesData:
    def __init__(self, id, product_id, date, daily_sales, price):
        self.id = id
        self.product_id = product_id
        self.date = date
        self.daily_sales = daily_sales
        self.price = price

    def getTrend(self):
        print("Daily sales:", self.daily_sales)

    def predictFutureSales(self):
        predicted_sales = self.daily_sales + 5
        print("Example predicted sales:", predicted_sales)


sales1 = SalesData(1, 1, "2026-10-11", 100, 50000)
sales1.getTrend()
sales1.predictFutureSales()