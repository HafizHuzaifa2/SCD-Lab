"""Customer review analysis."""


class Review:
    """Represent a product review and its basic sentiment."""

    def __init__(
        self,
        review_id: int,
        product_id: int,
        user_id: int,
        rating: int,
        comment: str,
    ) -> None:
        self.review_id = review_id
        self.product_id = product_id
        self.user_id = user_id
        self.rating = rating
        self.comment = comment

    def get_sentiment(self) -> str:
        """Classify sentiment using the original rating thresholds."""
        if self.rating >= 4:
            return "Positive review"
        if self.rating == 3:
            return "Neutral review"
        return "Negative review"

    def get_common_topics(self) -> str:
        return f"Review comment: {self.comment}"


def main() -> None:
    review = Review(1, 1, 1, 5, "Excellent product")
    print(review.get_sentiment())
    print(review.get_common_topics())


if __name__ == "__main__":
    main()
