"""CSV report generation for product analysis."""

import csv
from pathlib import Path


class Report:
    """Generate and track a product-analysis report."""

    def __init__(
        self,
        report_id: int,
        analysis_id: int,
        report_format: str,
    ) -> None:
        self.report_id = report_id
        self.analysis_id = analysis_id
        self.report_format = report_format
        self.file_path: Path | None = None

    def generate_pdf(self) -> str:
        """Return a clear placeholder until PDF support is implemented."""
        return "PDF generation will be implemented"

    def generate_csv(self, output_path: Path | None = None) -> Path:
        """Write a sample CSV report and return its path."""
        self.file_path = output_path or Path(__file__).with_name("report.csv")
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Product", "Sales", "Price"])
            writer.writerow(["Smartphone", 100, 50000])
        return self.file_path

    def download(self) -> str:
        """Return the generated report path, if one exists."""
        if self.file_path is None:
            return "No report has been generated"
        return f"Report file: {self.file_path}"


def main() -> None:
    report = Report(1, 1, "CSV")
    report_path = report.generate_csv()
    print(f"CSV report created: {report_path}")
    print(report.download())


if __name__ == "__main__":
    main()
