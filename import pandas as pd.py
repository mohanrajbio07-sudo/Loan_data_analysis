import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data= pd.read_csv("loans data.csv")

data["Interest.Rate"]= data["Interest.Rate"].str.replace("%"," ").astype(float)
data["Debt.To.Income.Ratio"]= data["Debt.To.Income.Ratio"].str.replace("%"," ").astype(float)

data["Loan.Length"] = data["Loan.Length"].str.extract(r'(\d+)').astype(float)
data=data.dropna(subset=["Loan.Length"])

data["FICO.Range"]=data["FICO.Range"].str.split('-').str[0].astype(int)

print(data.isnull().sum())

data["Monthly.Income"] = data["Monthly.Income"].fillna(data["Monthly.Income"].median())
print(data.isnull().sum())
data["Employment.Length"] = data["Employment.Length"].fillna(data["Employment.Length"].mode()[0])


print(data.dtypes)

data["Open.CREDIT.Lines"] = pd.to_numeric(data["Open.CREDIT.Lines"],errors="coerce")
data["Open.CREDIT.Lines"] = data["Open.CREDIT.Lines"].fillna(data["Open.CREDIT.Lines"].median())
print(data.isnull().sum())

data["Revolving.CREDIT.Balance"] = pd.to_numeric(data["Revolving.CREDIT.Balance"],errors="coerce")
data["Revolving.CREDIT.Balance"] = data["Revolving.CREDIT.Balance"].fillna(data["Revolving.CREDIT.Balance"].median())
print(data.isnull().sum())
data["Inquiries.in.the.Last.6.Months"] = data["Inquiries.in.the.Last.6.Months"].fillna(0)
print(data.isnull().sum())
data=data.drop(columns=["ID","Amount.Requested","State"])
print(data.isnull().sum())

data["Amount.Funded.By.Investors"] = pd.to_numeric(data["Amount.Funded.By.Investors"],errors="coerce")
data["Amount.Funded.By.Investors"] = (data["Amount.Funded.By.Investors"].fillna(data["Amount.Funded.By.Investors"].median()))

data["Debt.To.Income.Ratio"] = (data["Debt.To.Income.Ratio"].fillna(data["Debt.To.Income.Ratio"].mean()))
data["Home.Ownership"] = (data["Home.Ownership"].fillna(data["Home.Ownership"].mode()[0]))
print(data.isnull().sum())

data = data.to_csv("cleaned_loans 2.csv",index=False)

import os
os.makedirs("charts", exist_ok=True)


data = pd.read_csv("cleaned_loans 2.csv")

os.makedirs("charts", exist_ok=True)
plt.figure(figsize=(10,5))
plt.hist(data["Amount.Funded.By.Investors"], bins=50, edgecolor='black', color='steelblue')
plt.title("Distribution of Loan Amount Requested")
plt.xlabel("Amount Requested ($)")
plt.ylabel("Frequency")
plt.savefig("charts/01_loan_amount_dist.png", bbox_inches="tight")
plt.close()

data = pd.read_csv("cleaned_loans.csv")

print(data.columns.tolist())

sns.boxplot(data=data, x="Loan.Length", y="Interest.Rate", palette="Set2")
plt.title("Interest Rate by Loan Length")
plt.savefig("charts/02_rate_by_length.png", bbox_inches="tight")
plt.close()

purpose_rate = data.groupby("Home.Ownership")["Interest.Rate"].mean().sort_values(ascending=False)
purpose_rate.plot(kind="bar", color="coral", figsize=(12, 5))
plt.title('Average Interest Rate by Home.Ownership')
plt.savefig("charts/03_rate_by_purpose.png", bbox_inches="tight")
plt.close()

fico_rate = data.groupby('FICO.Range')['Interest.Rate'].mean().sort_index()
fico_rate.plot(kind='bar', color='teal', figsize=(12, 5))
plt.title('Average Interest Rate by FICO Range')
plt.savefig('charts/04_fico_vs_rate.png', bbox_inches='tight')
plt.close()

corr_cols = ['Interest.Rate', 'Debt.To.Income.Ratio',
             'Monthly.Income', 'Revolving.CREDIT.Balance', 'Open.CREDIT.Lines']
corr = data[corr_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap')
plt.savefig('charts/05_correlation_heatmap.png', bbox_inches='tight')
plt.close()










