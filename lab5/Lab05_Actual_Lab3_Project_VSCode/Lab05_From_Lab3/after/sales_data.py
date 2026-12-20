"""Sales history and simple example prediction."""


class SalesData:
    """Store a product's sales data for one date."""

    def __init__(
        self,
        record_id: int,
        product_id: int,
        date: str,
        daily_sales: int,
        price: float,
    ) -> None:
        self.record_id = record_id
        self.product_id = product_id
        self.date = date
        self.daily_sales = daily_sales
        self.price = price

    def get_trend(self) -> str:
        return f"Daily sales: {self.daily_sales}"

    def predict_future_sales(self) -> int:
        """Return the same illustrative +5 prediction as the original lab."""
        return self.daily_sales + 5


def main() -> None:
    sales = SalesData(1, 1, "2026-10-11", 100, 50000)
    print(sales.get_trend())
    print(f"Example predicted sales: {sales.predict_future_sales()}")


if __name__ == "__main__":
    main()
