class Analysis:
    def __init__(self, id, product_id, user_id, analysis_date, status):
        self.id = id
        self.product_id = product_id
        self.user_id = user_id
        self.analysis_date = analysis_date
        self.status = status

    def runAnalysis(self):
        self.status = "Completed"
        print("Product analysis completed")

    def getResults(self):
        print("Displaying analysis results")

    def generateReport(self):
        print("Generating analysis report")


analysis1 = Analysis(1, 1, 1, "2026-10-11", "Pending")
analysis1.runAnalysis()
analysis1.getResults()