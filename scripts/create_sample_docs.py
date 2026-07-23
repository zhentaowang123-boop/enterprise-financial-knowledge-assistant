from pathlib import Path

import pandas as pd
from docx import Document
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


OUTPUT_DIR = Path("data/sample_financial_docs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def create_pdf_report():
    pdf_path = OUTPUT_DIR / "quarterly_financial_report.pdf"

    styles = getSampleStyleSheet()
    story = []

    sections = [
        (
            "Quarterly Financial Report",
            "This report summarizes West Matrix Financial Services' Q2 performance."
        ),
        (
            "Revenue",
            "Total revenue for Q2 was $2.4 million, compared with $2.1 million in Q1. "
            "The increase was mainly driven by advisory services and recurring analytics retainers."
        ),
        (
            "Expenses",
            "Total operating expenses were $1.55 million. The largest expense categories were "
            "employee compensation, cloud software, and contractor payments."
        ),
        (
            "Profit Margin",
            "The Q2 operating margin was 35.4 percent, which is slightly above the company target of 35 percent."
        ),
        (
            "Management Notes",
            "Management recommends continuing investment in AI-assisted reporting tools and improving "
            "client retention among small business accounts."
        ),
    ]

    for title, text in sections:
        story.append(Paragraph(f"<b>{title}</b>", styles["Heading2"]))
        story.append(Paragraph(text, styles["BodyText"]))
        story.append(Spacer(1, 12))

    doc = SimpleDocTemplate(str(pdf_path))
    doc.build(story)


def create_word_policy():
    docx_path = OUTPUT_DIR / "financial_risk_policy.docx"

    doc = Document()
    doc.add_heading("Financial Risk Management Policy", level=1)

    paragraphs = [
        "The company monitors credit risk, market risk, liquidity risk, and operational risk.",
        "Credit risk should be reviewed monthly for all lending-related clients.",
        "Market risk should be evaluated when client portfolios have high exposure to equities, interest rates, or foreign exchange.",
        "Liquidity risk is considered high when available cash reserves fall below three months of operating expenses.",
        "Any high-risk client recommendation must be reviewed by a senior analyst before delivery.",
    ]

    for paragraph in paragraphs:
        doc.add_paragraph(paragraph)

    doc.save(docx_path)


def create_csv_loan_data():
    csv_path = OUTPUT_DIR / "loan_performance.csv"

    loan_df = pd.DataFrame([
        {
            "loan_id": "L001",
            "borrower_segment": "Small Business",
            "loan_amount": 120000,
            "status": "Current",
            "default_risk": "Low",
        },
        {
            "loan_id": "L002",
            "borrower_segment": "Real Estate",
            "loan_amount": 350000,
            "status": "Late",
            "default_risk": "Medium",
        },
        {
            "loan_id": "L003",
            "borrower_segment": "Consumer",
            "loan_amount": 25000,
            "status": "Current",
            "default_risk": "Low",
        },
        {
            "loan_id": "L004",
            "borrower_segment": "Small Business",
            "loan_amount": 200000,
            "status": "Default Watch",
            "default_risk": "High",
        },
        {
            "loan_id": "L005",
            "borrower_segment": "Healthcare",
            "loan_amount": 180000,
            "status": "Current",
            "default_risk": "Low",
        },
    ])

    loan_df.to_csv(csv_path, index=False)


def create_excel_portfolio_summary():
    xlsx_path = OUTPUT_DIR / "investment_portfolio_summary.xlsx"

    holdings_df = pd.DataFrame([
        {"asset_class": "US Equities", "allocation_percent": 42, "quarter_return_percent": 5.2},
        {"asset_class": "International Equities", "allocation_percent": 18, "quarter_return_percent": 3.1},
        {"asset_class": "Bonds", "allocation_percent": 25, "quarter_return_percent": 1.4},
        {"asset_class": "Cash", "allocation_percent": 10, "quarter_return_percent": 0.8},
        {"asset_class": "Alternatives", "allocation_percent": 5, "quarter_return_percent": 2.6},
    ])

    sector_df = pd.DataFrame([
        {"sector": "Technology", "allocation_percent": 24},
        {"sector": "Financial Services", "allocation_percent": 18},
        {"sector": "Healthcare", "allocation_percent": 14},
        {"sector": "Consumer Goods", "allocation_percent": 12},
        {"sector": "Energy", "allocation_percent": 7},
    ])

    with pd.ExcelWriter(xlsx_path) as writer:
        holdings_df.to_excel(writer, sheet_name="Holdings", index=False)
        sector_df.to_excel(writer, sheet_name="Sector Allocation", index=False)


def main():
    create_pdf_report()
    create_word_policy()
    create_csv_loan_data()
    create_excel_portfolio_summary()

    print("Sample financial documents created successfully.")
    print(f"Location: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()