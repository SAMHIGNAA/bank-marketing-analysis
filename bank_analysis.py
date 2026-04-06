"""
Bank Marketing Campaign Analysis
=================================
Problem  : Identify target customers for term deposit subscriptions
Dataset  : 45,211 customer records from Bank of Corporate (2017)
Tools    : Python, Pandas, Matplotlib
Author   : T V L N Samhigna
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

os.makedirs("output", exist_ok=True)

# ── 1. Load & Overview ────────────────────────────────────────────────────
print("Loading dataset...")
df = pd.read_csv("data/bank_marketing.csv")

total      = len(df)
subscribed = df['response'].sum()
conv_rate  = round(subscribed / total * 100, 1)

print(f"  Total customers   : {total:,}")
print(f"  Subscribed        : {subscribed:,}")
print(f"  Did not subscribe : {total - subscribed:,}")
print(f"  Conversion rate   : {conv_rate}%")

# ── 2. Analysis ────────────────────────────────────────────────────────────

# --- Age Group Analysis ---
age_conv = df.groupby('age group')['response'].agg(['sum','count'])
age_conv['rate'] = round(age_conv['sum'] / age_conv['count'] * 100, 1)
age_conv.index = ['<20','20-29','30-39','40-49','50-59','60-69','70-79','80-89','90+']

# --- Job Analysis ---
job_conv = df.groupby('job')['response'].agg(['sum','count'])
job_conv['rate'] = round(job_conv['sum'] / job_conv['count'] * 100, 1)
job_conv = job_conv.sort_values('rate', ascending=False)

# --- Balance Segments ---
df['balance_segment'] = pd.cut(
    df['balance'],
    bins=[-99999, 0, 1000, 5000, 10000, 999999],
    labels=['Negative','Low\n(<1K)','Medium\n(1K-5K)',
            'High\n(5K-10K)','Very High\n(>10K)']
)
bal_conv = df.groupby('balance_segment', observed=True)['response'].agg(
    ['sum','count'])
bal_conv['rate'] = round(bal_conv['sum'] / bal_conv['count'] * 100, 1)

# --- Contact Frequency ---
camp_conv = df.groupby('campaign')['response'].agg(['sum','count'])
camp_conv['rate'] = round(camp_conv['sum'] / camp_conv['count'] * 100, 1)
camp_conv = camp_conv[camp_conv['count'] >= 50].head(10)

# ── 3. Print Key Findings ─────────────────────────────────────────────────
print("\n" + "="*55)
print("  KEY FINDINGS — BANK MARKETING CAMPAIGN")
print("="*55)

print("\n📊 Conversion Rate by Age Group:")
for idx, row in age_conv.iterrows():
    bar = "█" * int(row['rate'] / 2)
    print(f"  {idx:<8} {row['rate']:>5}%  {bar}")

print("\n📊 Top 5 Jobs by Conversion Rate:")
for idx, row in job_conv.head(5).iterrows():
    print(f"  {idx:<20} {row['rate']:>5}%")

print("\n📊 Conversion Rate by Balance Segment:")
for idx, row in bal_conv.iterrows():
    label = str(idx).replace('\n', ' ')
    print(f"  {label:<20} {row['rate']:>5}%")

best_age  = age_conv['rate'].idxmax()
best_job  = job_conv['rate'].idxmax()
best_bal  = bal_conv['rate'].idxmax()
best_camp = camp_conv['rate'].idxmax()

print("\n" + "="*55)
print("  RECOMMENDATIONS")
print("="*55)
print(f"  ✔ Target age group    : {best_age}")
print(f"  ✔ Target job segment  : {best_job}")
print(f"  ✔ Target balance seg  : {str(best_bal).replace(chr(10),' ')}")
print(f"  ✔ Optimal contacts    : {best_camp} times")
print(f"  ✔ Overall conv rate   : {conv_rate}%")
print("="*55)

# ── 4. Visualisations ─────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(16, 11))
fig.suptitle(
    "Bank Marketing Campaign — Customer Conversion Analysis\n"
    f"Total Customers: {total:,}  |  Subscribed: {subscribed:,}"
    f"  |  Conversion Rate: {conv_rate}%",
    fontsize=13, fontweight='bold', y=1.01
)

# Panel 1 — Age Group Conversion
colors1 = ['#e74c3c' if v == age_conv['rate'].max()
           else '#3498db' for v in age_conv['rate']]
axes[0][0].bar(age_conv.index, age_conv['rate'], color=colors1)
axes[0][0].set_title("Conversion Rate by Age Group", fontweight='bold')
axes[0][0].set_ylabel("Conversion Rate (%)")
axes[0][0].axhline(y=conv_rate, color='green', linestyle='--',
                   linewidth=1.5, label=f'Avg {conv_rate}%')
axes[0][0].legend(fontsize=9)
for i, v in enumerate(age_conv['rate']):
    axes[0][0].text(i, v + 0.3, f"{v}%", ha='center', fontsize=9)

# Panel 2 — Top Jobs
top_jobs = job_conv.head(8)
colors2  = ['#e74c3c' if v == top_jobs['rate'].max()
            else '#9b59b6' for v in top_jobs['rate']]
axes[0][1].barh(top_jobs.index[::-1], top_jobs['rate'][::-1], color=colors2[::-1])
axes[0][1].set_title("Conversion Rate by Job Type", fontweight='bold')
axes[0][1].set_xlabel("Conversion Rate (%)")
axes[0][1].axvline(x=conv_rate, color='green', linestyle='--',
                   linewidth=1.5, label=f'Avg {conv_rate}%')
axes[0][1].legend(fontsize=9)
for i, v in enumerate(top_jobs['rate'][::-1]):
    axes[0][1].text(v + 0.2, i, f"{v}%", va='center', fontsize=9)

# Panel 3 — Balance Segment
colors3 = ['#e74c3c' if v == bal_conv['rate'].max()
           else '#e67e22' for v in bal_conv['rate']]
axes[1][0].bar(bal_conv.index, bal_conv['rate'], color=colors3)
axes[1][0].set_title("Conversion Rate by Account Balance",
                     fontweight='bold')
axes[1][0].set_ylabel("Conversion Rate (%)")
axes[1][0].axhline(y=conv_rate, color='green', linestyle='--',
                   linewidth=1.5, label=f'Avg {conv_rate}%')
axes[1][0].legend(fontsize=9)
for i, v in enumerate(bal_conv['rate']):
    axes[1][0].text(i, v + 0.3, f"{v}%", ha='center', fontsize=9)

# Panel 4 — Contact Frequency
colors4 = ['#e74c3c' if v == camp_conv['rate'].max()
           else '#2ecc71' for v in camp_conv['rate']]
axes[1][1].bar(camp_conv.index.astype(str),
               camp_conv['rate'], color=colors4)
axes[1][1].set_title("Conversion Rate by Number of Contacts",
                     fontweight='bold')
axes[1][1].set_xlabel("Number of Contacts (Campaign)")
axes[1][1].set_ylabel("Conversion Rate (%)")
axes[1][1].axhline(y=conv_rate, color='green', linestyle='--',
                   linewidth=1.5, label=f'Avg {conv_rate}%')
axes[1][1].legend(fontsize=9)
for i, v in zip(range(len(camp_conv)), camp_conv['rate']):
    axes[1][1].text(i, v + 0.3, f"{v}%", ha='center', fontsize=9)

plt.tight_layout()
plt.savefig("output/bank_insights.png", dpi=150, bbox_inches='tight')
print("\nChart saved → output/bank_insights.png")
print("\nDone!")
