class Review:
    def __init__(self, id, product_id, user_id, rating, comment):
        self.id = id
        self.product_id = product_id
        self.user_id = user_id
        self.rating = rating
        self.comment = comment

    def getSentiment(self):
        if self.rating >= 4:
            print("Positive review")
        elif self.rating == 3:
            print("Neutral review")
        else:
            print("Negative review")

    def getCommonTopics(self):
        print("Review comment:", self.comment)


review1 = Review(1, 1, 1, 5, "Excellent product")
review1.getSentiment()
review1.getCommonTopics()