"""Geographic demand information for products."""


class Location:
    """Represent demand for a product in a geographic location."""

    def __init__(
        self,
        location_id: int,
        product_id: int,
        city: str,
        province: str,
        country: str,
        demand: int,
    ) -> None:
        self.location_id = location_id
        self.product_id = product_id
        self.city = city
        self.province = province
        self.country = country
        self.demand = demand

    def get_top_cities(self) -> str:
        return f"City: {self.city}"

    def get_demand_trend(self) -> str:
        return f"Demand in {self.city} is {self.demand}"


def main() -> None:
    location = Location(1, 1, "Karachi", "Sindh", "Pakistan", 500)
    print(location.get_top_cities())
    print(location.get_demand_trend())


if __name__ == "__main__":
    main()
