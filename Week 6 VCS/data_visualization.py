import matplotlib.pyplot as plt 
import seaborn as sns
import pandas as pd

df = pd.read_csv("nepal_bank_transactions.csv")

df["date"] = pd.to_datetime(df["date"])

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (9, 5)

df["year_month"] = df["date"].dt.to_period("M").astype(str)
print(df.head(2))

monthly = df.groupby("year_month").size()

plt.figure()
plt.plot(monthly.index, monthly.values, marker="o", color="#2E7D32")
plt.title("Monthly Transaction Volume, 2024")
plt.xlabel("Month")
plt.ylabel("Number of Transactions")
plt.xticks(rotation=45)
plt.axvspan("2024-10", "2024-11", color="orange", alpha=0.15, label="Dashain/Tihar season")
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))

plt.plot(
    monthly.index,
    monthly.values,
    marker="o",
    linewidth=2,
)

plt.title("Monthly Transaction Volume (2024)")
plt.xlabel("Month")
plt.ylabel("Number of Transactions")

plt.xticks(rotation=45)

plt.axvspan("2024-10", "2024-11", alpha=0.2, label="Dashain/Tihar")

plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()
plt.show()

withdrawals = df[df["transaction_type"] == "Cash Withdrawal"]

plt.figure()
plt.hist(withdrawals["amount_npr"], bins=20, color="#1565C0", edgecolor="white")
plt.title("Distribution of ATM/Counter Cash Withdrawal Amounts")
plt.xlabel("Amount (NPR)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

plt.figure()
sns.boxplot(data=df, x="channel", y="processing_time_ms", hue="channel",
            palette="Set2", legend=False)
plt.title("Processing Time by Channel")
plt.xlabel("Channel")
plt.ylabel("Processing Time (ms)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

pivot = pd.crosstab(df["channel"], df["transaction_status"])

plt.figure()
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Transaction Status by Channel")
plt.ylabel("Channel")
plt.xlabel("Status")
plt.tight_layout()
plt.show()

account_counts = df["account_type"].value_counts()

plt.figure()
plt.pie(account_counts.values, labels=account_counts.index, autopct="%1.1f%%",
        colors=sns.color_palette("pastel"))
plt.title("Transaction Share by Account Type")
plt.tight_layout()
plt.show()