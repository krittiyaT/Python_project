"""Load Northwind CSV files into the DuckDB database used by dbt."""

from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DB_PATH = ROOT / "northwind_dw.duckdb"

SOURCES = {
    "customer": "raw/customer.csv",
    "employees": "raw/employees.csv",
    "order_details": "raw/order_details.csv",
    "orders": "raw/orders.csv",
    "products": "raw/products.csv",
    "shippers": "raw/shippers.csv",
    "suppliers": "raw/suppliers.csv",
    "legacy_orders": "legacy/orders.csv",
    "legacy_order_details": "legacy/order_details.csv",
}


def main() -> None:
    source_files = {
        table: DATA_DIR / relative_path for table, relative_path in SOURCES.items()
    }
    missing_files = [path for path in source_files.values() if not path.is_file()]
    if missing_files:
        missing = "\n".join(str(path) for path in missing_files)
        raise FileNotFoundError(f"Missing source CSV file(s):\n{missing}")

    con = duckdb.connect(str(DB_PATH))
    try:
        con.execute("CREATE SCHEMA IF NOT EXISTS raw")

        print(f"Loading raw data into {DB_PATH.name}")
        for table, csv_path in source_files.items():
            csv_path_sql = csv_path.as_posix().replace("'", "''")
            con.execute(
                f"""
                CREATE OR REPLACE TABLE raw.{table} AS
                SELECT *
                FROM read_csv('{csv_path_sql}', header = true)
                """
            )
            row_count = con.execute(
                f"SELECT COUNT(*) FROM raw.{table}"
            ).fetchone()[0]
            print(f"  raw.{table:<22} {row_count:>6,} rows")
    finally:
        con.close()

    print("Done. Next, run dbt.")


if __name__ == "__main__":
    main()
