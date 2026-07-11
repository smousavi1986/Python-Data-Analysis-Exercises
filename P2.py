import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
# ۱. خواندن فایل
try:
    df = pd.read_csv("D:/تمرین هوش مصنوعی/data.csv")
except FileNotFoundError:
    print("خطا: فایل Book1.csv پیدا نشد.")
    exit()
# ۲. تعریف ستون‌های درآمد
income_cols = [
    'January income', 'February income', 'March income', 'April income',
    'May income', 'June income', 'July income', 'August income',
    'September income', 'October income', 'November income', 'December income'
]
# ۳. محاسبه میانگین درآمد برای هر فرد
df['Average Income'] = df[income_cols].mean(axis=1)
# ۴. آماده‌سازی داده‌ها
names = df['Name'].values
averages = df['Average Income'].values
# ۵. رسم نمودار میله‌ای
plt.figure(figsize=(14, 7))
colors = plt.cm.viridis(np.linspace(0, 1, len(names)))
bars = plt.bar(names, averages, color=colors, edgecolor='black', alpha=0.8)

for bar in bars:
    height = bar.get_height() # ارتفاع میله (مقدار میانگین) را می‌گیرد
    plt.text(bar.get_x() + bar.get_width()/2., height + (height * 0.01), # موقعیت X و Y
             f'{height:.2f}', # فرمت عدد: ۲ رقم اعشار
             ha='center',      # تراز افقی: وسط
             va='bottom',      # تراز عمودی: پایین
             fontsize=10,      # اندازه فونت
             fontweight='bold') # ضخیم کردن متن
# # --------------------------------------------
# ۶. زیباسازی نمودار
plt.title('Average Monthly Income per Person', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Employee Name', fontsize=12)
plt.ylabel('Average Income', fontsize=12)

plt.xticks(rotation=45, ha='right') 
plt.grid(axis='y', linestyle='--', alpha=0.4)

# تنظیم فاصله برای اینکه متن‌ها و نام‌ها بیرون نزنند
plt.tight_layout()

# ۷. نمایش نمودار
plt.show()