"""Text-to-SQL prototype simulating LLaMA 3 conversion logic.

Usage:
    python text_to_sql_prototype.py

Prints each sample natural language query alongside the SQL a
LLaMA 3-style model would be expected to generate for the schema below.
"""

import re

SCHEMA_DEFINITION = """\
CREATE TABLE energy_data (
    id INT PRIMARY KEY,
    year INT,
    consumption FLOAT,
    region TEXT
);"""


def generate_sql(natural_language_query: str, schema_definition: str) -> str:
    """Simulate a LLaMA 3-like text-to-SQL model with rule-based matching.

    In production this function would send `schema_definition` and the query
    to the model as a prompt; here hardcoded patterns stand in for it.
    """
    q = natural_language_query.lower()

    # "total energy consumption for 2023"
    m = re.search(r"total .*consumption .*(\d{4})", q)
    if m:
        return f"SELECT SUM(consumption) FROM energy_data WHERE year = {m.group(1)};"

    # "regions with consumption above 1000"
    m = re.search(r"regions? with consumption (?:above|over|greater than) (\d+)", q)
    if m:
        return (
            "SELECT DISTINCT region FROM energy_data "
            f"WHERE consumption > {m.group(1)};"
        )

    # "show consumption for California"
    m = re.search(r"consumption (?:for|in) ([a-z ]+)$", q)
    if m:
        region = m.group(1).strip().title()
        return f"SELECT year, consumption FROM energy_data WHERE region = '{region}';"

    # "average consumption by region"
    if "average" in q and "region" in q:
        return "SELECT region, AVG(consumption) FROM energy_data GROUP BY region;"

    # "how many records"
    if "how many" in q:
        return "SELECT COUNT(*) FROM energy_data;"

    return "-- Unable to translate query (model would attempt generation here)"


SAMPLE_QUERIES = [
    "What is the total energy consumption for 2023?",
    "List all regions with consumption above 1000",
    "Show consumption for California",
    "What is the average consumption by region?",
    "How many records are in the dataset?",
]


def main() -> None:
    print("Schema:")
    print(SCHEMA_DEFINITION)
    print("=" * 60)
    for nl_query in SAMPLE_QUERIES:
        sql = generate_sql(nl_query, SCHEMA_DEFINITION)
        print(f"NL : {nl_query}")
        print(f"SQL: {sql}")
        print("-" * 60)


if __name__ == "__main__":
    # ponytail: minimal self-check — fails loudly if a rule breaks
    assert "SUM" in generate_sql("total consumption for 2023", SCHEMA_DEFINITION)
    assert "California" in generate_sql("Show consumption for California", SCHEMA_DEFINITION)
    main()
