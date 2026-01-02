import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF


# Load Dataset

df = pd.read_csv("sales.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Price"]

 
# Data Analysis

total_revenue = df["Revenue"].sum()
average_order_value = df["Revenue"].mean()

top_region = df.groupby("Region")["Revenue"].sum().idxmax()
top_product = df.groupby("Product")["Revenue"].sum().idxmax()

 
# Plot: Revenue by Region

region_sales = df.groupby("Region")["Revenue"].sum()

plt.figure()
region_sales.plot(kind="bar")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.show()


# Plot: Monthly Sales Trend

df["Month"] = df["Date"].dt.month
monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()


# PDF Summary Report

pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Sales Analysis Summary Report", ln=True)

pdf.ln(5)
pdf.set_font("Arial", size=12)
pdf.cell(0, 10, f"Total Revenue: Rs. {total_revenue}", ln=True)
pdf.cell(0, 10, f"Average Order Value: Rs. {round(average_order_value, 2)}", ln=True)
pdf.cell(0, 10, f"Top Performing Region: {top_region}", ln=True)
pdf.cell(0, 10, f"Top Selling Product: {top_product}", ln=True)

pdf.ln(5)
pdf.set_font("Arial", "B", 12)
pdf.cell(0, 10, "Key Insights:", ln=True)

pdf.set_font("Arial", size=11)
pdf.multi_cell(
    0, 8,
    "- Mobile generates the highest revenue.\n"
    "- North region contributes significantly to total sales.\n"
    "- Sales increase steadily across months.\n"
)

# Add images to PDF
pdf.ln(5)
pdf.image("region_sales.png", x=10, w=180)

pdf.ln(5)
pdf.image("monthly_sales.png", x=10, w=180)

# Save PDF
pdf.output("sales_summary_report.pdf")

print("✅ Sales analysis completed successfully")
print("📄 PDF generated: sales_summary_report.pdf")
