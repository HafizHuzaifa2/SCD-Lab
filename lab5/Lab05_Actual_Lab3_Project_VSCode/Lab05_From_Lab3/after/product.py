"""Product model for AI Product Intelligence."""


class Product:
    """Store the basic details of a product."""

    def __init__(
        self,
        product_id: int,
        name: str,
        category: str,
        price: float,
        description: str,
    ) -> None:
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.description = description

    def get_sales_data(self) -> str:
        return f"Getting sales data for {self.name}"

    def get_reviews(self) -> str:
        return f"Getting reviews for {self.name}"

    def get_price_trend(self) -> str:
        return f"Showing price trend for {self.name}"


def main() -> None:
    product = Product(
        1, "Smartphone", "Electronics", 50000, "Android phone"
    )
    print(product.get_price_trend())


if __name__ == "__main__":
    main()
