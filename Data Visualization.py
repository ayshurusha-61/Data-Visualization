import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create Data
np.random.seed(42)
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
categories = ['Electronics','Fashion','Home','Beauty']
data = []
for m in months:
    for c in categories:
        data.append([m, c, np.random.randint(8000, 25000), np.random.randint(200, 800)])
df = pd.DataFrame(data, columns=['Month','Category','Sales','Orders'])

# 2. Tables
monthly = df.groupby('Month')[['Sales','Orders']].sum().reset_index()
cat_summary = df.groupby('Category')[['Sales','Orders']].mean().round(0).reset_index()
print(monthly)
print(cat_summary)

# 3. Dashboard - 4 Charts in 1 Photo
fig, axes = plt.subplots(2,2, figsize=(12,9))
fig.suptitle('TASK 3: Data Visualization - Sales Dashboard', fontsize=16, fontweight='bold')

cat_total = df.groupby('Category')['Sales'].sum()
axes[0,0].bar(cat_total.index, cat_total.values, color=['#4C72B0','#DD8452','#55A868','#C44E52'])
axes[0,0].set_title('Total Sales by Category')

axes[0,1].plot(monthly['Month'], monthly['Sales'], marker='o', color='#FF6B35', linewidth=2.5)
axes[0,1].set_title('Monthly Sales Trend')

axes[1,0].pie(cat_total, labels=cat_total.index, autopct='%1.1f%%')
axes[1,0].set_title('Sales Share by Category')

corr = df[['Sales','Orders']].corr()
axes[1,1].imshow(corr.values, cmap='Blues')
axes[1,1].set_title('Correlation Heatmap')
plt.tight_layout()
plt.show()