
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown

from agents.data_loader import DataLoader
from agents.data_profiler import DataProfiler
from agents.data_cleaner import DataCleaner
from agents.statistical_analyzer import StatisticalAnalyzer
from agents.anomaly_detector import AnomalyDetector
from agents.ai_insights import AIInsightsAgent
from agents.report_generator import ReportGenerator


console = Console()

BASE_DIR = Path(__file__).resolve().parent


def display_overview(overview):

    table = Table(title="Dataset Overview")

    table.add_column("Property", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Total Rows", str(overview["rows"]))
    table.add_row("Total Columns", str(overview["columns"]))
    table.add_row("Memory Usage", f'{overview["memory_usage"]} KB')

    console.print(table)

    console.print("\n[bold cyan]Column Names:[/bold cyan]")

    for column in overview["column_names"]:
        console.print(f" • {column}")


def display_profile(profile):

    console.print("\n[bold cyan]DATA QUALITY PROFILE[/bold cyan]")

    table = Table()

    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Total Rows", str(profile["total_rows"]))
    table.add_row("Total Columns", str(profile["total_columns"]))
    table.add_row("Duplicate Rows", str(profile["duplicate_rows"]))

    missing = sum(profile["missing_values"].values())

    table.add_row("Total Missing Values", str(missing))

    console.print(table)


def display_statistics(statistics):

    console.print("\n[bold cyan]BUSINESS ANALYSIS[/bold cyan]")

    table = Table()

    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")

    table.add_row(
        "Total Revenue",
        f'{statistics["total_revenue"]:,.2f}'
    )

    table.add_row(
        "Average Sales",
        f'{statistics["average_sales"]:,.2f}'
    )

    table.add_row(
        "Highest Sale",
        f'{statistics["highest_sale"]:,.2f}'
    )

    table.add_row(
        "Lowest Sale",
        f'{statistics["lowest_sale"]:,.2f}'
    )

    table.add_row(
        "Transactions",
        str(statistics["total_transactions"])
    )

    console.print(table)


def display_anomalies(anomalies):

    console.print("\n[bold cyan]ANOMALY DETECTION[/bold cyan]")

    table = Table()

    table.add_column("Column", style="cyan")
    table.add_column("Anomalies", style="yellow")

    for column, details in anomalies["column_results"].items():

        table.add_row(
            column,
            str(details["anomaly_count"])
        )

    console.print(table)

    console.print(
        f'Total anomalous records: {anomalies["total_anomaly_records"]}'
    )


def main():

    console.print(
        Panel(
            "[bold cyan]AI DATA ANALYST AGENT[/bold cyan]\n"
            "Automated Data Analysis | AI Insights | Business Reporting",
            border_style="blue"
        )
    )

    try:

        file_name = console.input(
            "\n[bold yellow]Enter dataset path "
            "(default: sample_data/sales_data.csv): [/bold yellow]"
        ).strip()

        if not file_name:

            file_path = BASE_DIR / "sample_data" / "sales_data.csv"

        else:

            file_path = Path(file_name)

            if not file_path.is_absolute():
                file_path = BASE_DIR / file_path

        # 1. DATA LOADING
        console.rule("[bold blue]1. DATA LOADING[/bold blue]")

        loader = DataLoader()

        df = loader.load_data(file_path)

        overview = loader.get_overview(df)

        console.print("[green]Dataset loaded successfully![/green]")

        display_overview(overview)

        # 2. DATA PROFILING
        console.rule("[bold blue]2. DATA PROFILING[/bold blue]")

        profiler = DataProfiler()

        profile = profiler.profile_data(df)

        display_profile(profile)

        # 3. DATA CLEANING
        console.rule("[bold blue]3. DATA CLEANING[/bold blue]")

        cleaner = DataCleaner()

        cleaned_df, cleaning_report = cleaner.clean_data(df)

        console.print("[green]Data cleaning completed![/green]")
        console.print(cleaning_report)

        # 4. STATISTICAL ANALYSIS
        console.rule("[bold blue]4. STATISTICAL ANALYSIS[/bold blue]")

        analyzer = StatisticalAnalyzer()

        statistics = analyzer.analyze(cleaned_df)

        display_statistics(statistics)

        # 5. ANOMALY DETECTION
        console.rule("[bold blue]5. ANOMALY DETECTION[/bold blue]")

        detector = AnomalyDetector()

        anomalies = detector.detect_anomalies(cleaned_df)

        display_anomalies(anomalies)

        # 6. AI BUSINESS INSIGHTS
        console.rule("[bold blue]6. AI BUSINESS INSIGHTS[/bold blue]")

        insights_agent = AIInsightsAgent()

        ai_result = insights_agent.generate_insights(cleaned_df)

        console.print(
            Panel(
                Markdown(ai_result["insights"]),
                title=f'AI Insights - {ai_result["mode"].upper()} MODE',
                border_style="green"
            )
        )

        # 7. REPORT GENERATION
        console.rule("[bold blue]7. REPORT GENERATION[/bold blue]")

        report_generator = ReportGenerator()

        anomaly_summary = {
            column: {
                "anomaly_count": details["anomaly_count"],
                "anomaly_values": details["anomaly_values"]
            }
            for column, details in anomalies["column_results"].items()
        }

        outputs = report_generator.generate_all(
            cleaned_df,
            statistics,
            ai_result["insights"],
            anomaly_summary
        )

        console.print(
            "[bold green]Reports generated successfully![/bold green]"
        )

        console.print(f"\nPDF: {outputs['pdf']}")
        console.print(f"Excel: {outputs['excel']}")

        console.print("\n[bold cyan]Generated Charts:[/bold cyan]")

        for chart in outputs["charts"]:
            console.print(str(chart))

        console.print(
            Panel(
                "[bold green]DATA ANALYSIS COMPLETED SUCCESSFULLY![/bold green]\n"
                "All seven agents executed successfully.",
                border_style="green"
            )
        )

    except Exception as error:

        console.print(
            Panel(
                f"[bold red]Execution Failed:[/bold red]\n{error}",
                title="Error",
                border_style="red"
            )
        )


if __name__ == "__main__":
    main()
