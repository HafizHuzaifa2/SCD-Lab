"""Product demographic information."""


class Demographics:
    """Represent demographic counts for a product."""

    def __init__(
        self,
        record_id: int,
        product_id: int,
        age_group: str,
        gender: str,
        count: int,
    ) -> None:
        self.record_id = record_id
        self.product_id = product_id
        self.age_group = age_group
        self.gender = gender
        self.count = count

    def get_age_groups(self) -> str:
        return f"Age group: {self.age_group}"

    def get_gender_split(self) -> str:
        return f"Gender: {self.gender}; Count: {self.count}"


def main() -> None:
    demographics = Demographics(1, 1, "18-25", "Male", 120)
    print(demographics.get_age_groups())
    print(demographics.get_gender_split())


if __name__ == "__main__":
    main()
