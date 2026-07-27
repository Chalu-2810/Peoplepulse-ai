"""
PeoplePulse AI — Export Helpers
==================================
Excel and PDF export generation for dashboard data.

Phase 4 (Enterprise Modernization Specification): extracted from
helpers.py's God Module. Content unchanged from the original, including
the lazy reportlab import inside to_pdf_bytes.
"""

from io import BytesIO

import pandas as pd
from openpyxl.utils import get_column_letter


def to_excel_bytes(df: pd.DataFrame, sheet_name="Data") -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name=sheet_name)
        worksheet = writer.sheets[sheet_name]
        # Auto-fit columns (approx). Phase 6 (EMS): previously used
        # chr(65 + i if i < 26 else 65), which mapped every column past
        # index 25 to column "A" — confirmed bug, fixed here using
        # openpyxl's get_column_letter, which is correct for any number
        # of columns (AA, AB, ... beyond Z).
        for i, col in enumerate(df.columns):
            max_len = max(df[col].astype(str).map(len).max(), len(col)) + 2
            worksheet.column_dimensions[get_column_letter(i + 1)].width = min(max_len, 40)
    return buffer.getvalue()


def to_pdf_bytes(title: str, kpi_dict: dict, table_df: pd.DataFrame = None) -> bytes:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.units import inch

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                             topMargin=0.6*inch, bottomMargin=0.6*inch)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("CustomTitle", parent=styles["Title"],
                                  textColor=colors.HexColor("#0066CC"), fontSize=20)
    elements = [Paragraph(title, title_style), Spacer(1, 12)]

    elements.append(Paragraph("Key Metrics", styles["Heading2"]))
    kpi_data = [[k, str(v)] for k, v in kpi_dict.items()]
    kpi_table = Table(kpi_data, colWidths=[3*inch, 2.5*inch])
    kpi_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#E6F1FB")),
        ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#D3D1C7")),
        ("FONTSIZE", (0,0), (-1,-1), 10),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [colors.white, colors.HexColor("#F7F6F2")]),
        ("PADDING", (0,0), (-1,-1), 6),
    ]))
    elements.append(kpi_table)
    elements.append(Spacer(1, 20))

    if table_df is not None and len(table_df) > 0:
        elements.append(Paragraph("Detail Table", styles["Heading2"]))
        table_data = [list(table_df.columns)] + table_df.head(30).values.tolist()
        table_data = [[str(c) for c in row] for row in table_data]
        detail_table = Table(table_data, repeatRows=1)
        detail_table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#0066CC")),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("FONTSIZE", (0,0), (-1,-1), 7),
            ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#D3D1C7")),
            ("ROWBACKGROUNDS", (1,0), (-1,-1), [colors.white, colors.HexColor("#F7F6F2")]),
            ("PADDING", (0,0), (-1,-1), 3),
        ]))
        elements.append(detail_table)

    doc.build(elements)
    return buffer.getvalue()
