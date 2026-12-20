import csv


class Report:
    def __init__(self, id, analysis_id, format):
        self.id = id
        self.analysis_id = analysis_id
        self.format = format
        self.file_path = ""

    def generatePDF(self):
        print("PDF generation will be implemented")

    def generateCSV(self):
        self.file_path = "report.csv"

        with open(self.file_path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Product", "Sales", "Price"])
            writer.writerow(["Smartphone", 100, 50000])

        print("CSV report created:", self.file_path)

    def download(self):
        print("Report file:", self.file_path)


report1 = Report(1, 1, "CSV")
report1.generateCSV()
report1.download()