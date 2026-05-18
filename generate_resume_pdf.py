from markdown_pdf import MarkdownPdf, Section


resume_markdown = """
# FERNANDA O’MALLEY
Thornhill, ON, L3T 4C6 | (647) 677-3721 | fernandaomalley@gmail.com | [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)

### PROFESSIONAL SUMMARY
Strategic, results-driven procurement and supply chain professional with over a decade of experience in strategic sourcing, end-to-end (E2E) supply chain optimization, and financial management. Proven track record of leading high-impact initiatives, managing multi-million-dollar budgets, and driving product cost optimization. Expert in developing supplier performance scorecards, negotiating contracts, and leveraging advanced data analytics to guide corporate procurement decisions and operational efficiency.

### CORE COMPETENCIES
* **Procurement & Sourcing:** Strategic Sourcing, RFP & Bid Evaluation, Contract Negotiation & Administration
* **Supply Chain & Operations:** End-to-End (E2E) Optimization, Vendor Performance Scorecards, Process Improvement, SOP Development
* **Finance & Analytics:** Cost Optimization, Budgeting ($2M+), Advanced Data Analytics, Cross-Functional Leadership
* **Technical Tools:** SAP ERP, Concur Expense Systems, Power BI, SQL, Python, Advanced Excel, Hyperion

---

### PROFESSIONAL EXPERIENCE

**Labatt Breweries of Canada (Anheuser-Busch InBev)** | Toronto, ON
**Portfolio Optimization Manager** | *September 2023 – Present*
* Spearhead product cost-optimization initiatives by partnering with national and global procurement teams to execute material changes and rigorous supplier evaluations.
* Develop and maintain regional supplier performance scorecards, tracking critical KPIs such as service levels, supply chain efficiency, loss prevention, volume, and profitability.
* Lead cross-functional initiatives, aligning supply chain strategies with corporate financial goals in collaboration with Finance, Procurement, Commercial, and Planning leadership.
* Manage the national supply chain loss budget, leveraging historical data and spend forecasts to implement cost-effective purchasing and operational practices.
* Authored the "Supply Chain Loss Prevention Handbook" and facilitated interactive training workshops to standardize best practices across the national network.
* Consistently exceed cost-savings targets through data-driven procurement and vendor management strategies.

**Beyond Beer Sales & Operations Planning (S&OP) Manager** | *January 2023 – August 2023*
* Managed fixed-cost budgets for the Beyond Beer portfolio, executing comprehensive month-end financial routines including accruals and general ledger mapping.
* Administered product configurations and plant creations in SAP and third-party Warehouse Management Systems (WMS), ensuring flawless data integrity and reporting accuracy.
* Supported the successful rollout and implementation of upgraded transportation logistics systems.
* Directed root-cause analysis and implemented mitigation strategies to reduce supply chain losses and optimize operational spend.

**Logistics Analyst** | *September 2021 – January 2023*
* Audited third-party warehouses and carriers to ensure strict compliance with negotiated procurement contracts and service level agreements (SLAs).
* Validated and processed invoices and purchase orders to maintain rigorous financial and administrative controls.
* Tracked operational KPIs to maximize warehouse occupancy, minimize inventory damage, and ensure perfect order fulfillment (OTIF).
* Facilitated product quality testing and repackaging initiatives to uphold brand and supplier compliance standards.

**Grimco Canada** | Toronto, ON
**Purchasing Analyst** | *April 2017 – September 2021*
* Led complex pricing, commercial term, and delivery negotiations with domestic and international suppliers to secure optimal service levels and manage inventory fulfillment across Canada.
* Tracked and analyzed supplier lead times and delivery compliance against SLA requirements.
* Managed payment disbursements and estimated Days of Inventory (DOI) utilizing Hyperion and advanced Excel modeling.

**British Embassy / Foreign, Commonwealth & Development Office** | Brasilia, Brazil
**Financial & Procurement Analyst** | *November 2014 – July 2016*
* Oversaw a monthly budget exceeding $2M across multiple currencies (USD, GBP, BRL), executing daily bank reconciliations and comprehensive month-end financial reporting.
* Managed supplier onboarding, credit checks, and approvals in strict compliance with UK Government procurement policies and international standards.
* Audited corporate credit card allocations and purchase orders to ensure departmental adherence to assigned budget limits.
* Led financial workshops to train internal stakeholders on policy compliance, expense management, and procurement best practices.

**Caixa Seguros** | Brasilia, Brazil
**Financial Analyst** | *June 2012 – September 2014*
* Leveraged SAP ERP to process vendor payments, allocate corporate funds, and reconcile accounts.
* Authored detailed Standard Operating Procedures (SOPs) and user guides for the finance department to enhance operational consistency.
* Standardized communication protocols with customers and suppliers regarding payment schedules and reconciliations.

---

### EDUCATION & CREDENTIALS

* **Financial Technology Boot Camp (Data Analytics & Python)** | University of Toronto | *2021*
* **Bachelor of Business Administration (BBA)** | UPIS - Union of Pioneer Integration Social | *2009 – 2013*

### LANGUAGES
* **English** (Fluent)
* **Portuguese** (Native)
"""


def main() -> None:
    pdf = MarkdownPdf(toc_level=0)
    pdf.add_section(Section(resume_markdown))

    output_filename = "Fernanda_OMalley_Resume.pdf"
    pdf.save(output_filename)
    print(f"Successfully generated {output_filename}!")


if __name__ == "__main__":
    main()
