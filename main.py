import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('resault.xlsx',header=0)
print(df['مجموع'].sum())
print(df.count)
month = df.groupby('ماه')['مجموع'].sum().sort_values(ascending=False)
print(month)
print(df['تعداد'].sum())

'''top_products_bycount = df.groupby("کالا")["تعداد"].sum()
top_products_bycount = top_products_bycount.sort_values(ascending=False)
print(top_products_bycount.head(10))

top_product_byprice = df.groupby("کالا")["مجموع"].sum()
top_product_byprice = top_product_byprice.sort_values(ascending=False)
print(top_product_byprice.head(10))

brand_best_product =  df.groupby(['کالا','کد کالا','برند'])['تعداد'].sum().reset_index()
brand_best_product = brand_best_product.sort_values('تعداد',ascending=False)
brand_best_product = brand_best_product.groupby('برند')
print(brand_best_product.head(1))

brand_share = df.groupby('برند')['مجموع'].sum().reset_index()

pie_data = brand_share.copy()

# محاسبه آستانه ۴.۵ درصد
threshold = pie_data['مجموع'].sum() * 0.02

# دسته بندی برندهای کوچک
pie_data.loc[
    pie_data['مجموع'] < threshold, 'برند'
] = 'متفرقه'

pie_data = pie_data.groupby('برند')['مجموع'].sum().reset_index()

pie_data = pie_data.sort_values('مجموع', ascending=False)

# تنظیم رنگ ها
colors = sns.color_palette('husl', n_colors=len(pie_data))

# رسم نمودار
plt.figure(figsize=(12, 8))

wedges, _, _ = plt.pie(
    pie_data['مجموع'],
    colors=colors,
    autopct='%1.1f%%',
    startangle=90
)

plt.legend(
    wedges,
    pie_data['برند'],
    title='برندها',
    loc='center left',
    bbox_to_anchor=(1, 0.5)
)

plt.tight_layout()
plt.show()'''