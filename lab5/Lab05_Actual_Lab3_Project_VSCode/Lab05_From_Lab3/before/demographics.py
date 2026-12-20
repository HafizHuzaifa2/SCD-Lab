class Demographics:
    def __init__(self, id, product_id, age_group, gender, count):
        self.id = id
        self.product_id = product_id
        self.age_group = age_group
        self.gender = gender
        self.count = count

    def getAgeGroups(self):
        print("Age group:", self.age_group)

    def getGenderSplit(self):
        print("Gender:", self.gender)
        print("Count:", self.count)


demo1 = Demographics(1, 1, "18-25", "Male", 120)
demo1.getAgeGroups()
demo1.getGenderSplit()