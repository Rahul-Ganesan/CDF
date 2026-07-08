"""Home Energy Audit report generator.

Usage:
    pip install reportlab
    python generate_report.py

Output: energy_audit_report.pdf in the same directory as this script.
"""

from pathlib import Path

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.lib import colors

AUDIT_DATA = {
    "home_type": "House",
    "year_built": 1990,
    "square_footage": 2100,
    "insulation_quality": "Average",
    "heating_system": "Natural gas furnace (2008)",
    "windows": "Double-pane, some failed seals",
    "estimated_annual_energy_cost": "$2,450",
    "recommendations": [
        "Seal air leaks around doors, windows, and attic penetrations",
        "Upgrade to LED lights throughout the home",
        "Add attic insulation to reach R-49",
        "Install a programmable smart thermostat",
        "Replace failed double-pane window seals",
    ],
}

OUTPUT_PATH = Path(__file__).parent / "energy_audit_report.pdf"


def build_report(data: dict, output_path: Path) -> None:
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=LETTER,
        title="Home Energy Audit Report",
    )

    story = [
        Paragraph("Home Energy Audit Report", styles["Title"]),
        Spacer(1, 0.25 * inch),
        Paragraph("Key Audit Findings", styles["Heading2"]),
    ]

    findings = [
        ["Home Type", data["home_type"]],
        ["Year Built", str(data["year_built"])],
        ["Square Footage", str(data["square_footage"])],
        ["Insulation Quality", data["insulation_quality"]],
        ["Heating System", data["heating_system"]],
        ["Windows", data["windows"]],
        ["Estimated Annual Energy Cost", data["estimated_annual_energy_cost"]],
    ]
    table = Table(findings, colWidths=[2.5 * inch, 3.5 * inch])
    table.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("BACKGROUND", (0, 0), (0, -1), colors.whitesmoke),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    story.append(table)

    story.append(PageBreak())
    story.append(Paragraph("Recommendations", styles["Heading2"]))
    story.append(
        ListFlowable(
            [
                ListItem(Paragraph(rec, styles["Normal"]))
                for rec in data["recommendations"]
            ],
            bulletType="1",
        )
    )
    story.append(Spacer(1, 0.25 * inch))
    story.append(
        Paragraph(
            "These recommendations are ordered by typical cost-effectiveness. "
            "Consult a licensed contractor before major upgrades.",
            styles["Italic"],
        )
    )

    doc.build(story)


if __name__ == "__main__":
    build_report(AUDIT_DATA, OUTPUT_PATH)
    print(f"Report saved to {OUTPUT_PATH}")
