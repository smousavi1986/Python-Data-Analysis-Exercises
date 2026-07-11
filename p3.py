import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ۱. خواندن فایل داده‌ها
# اگر فایل در مسیر دیگری است، مسیر کامل را وارد کنید
df = pd.read_csv("D:/تمرین هوش مصنوعی/data.csv")

# ۲. تعریف لیست ماه‌ها (ستون‌های درآمد)
income_cols = [
    'January income', 'February income', 'March income', 'April income',
    'May income', 'June income', 'July income', 'August income',
    'September income', 'October income', 'November income', 'December income'
]

# ۳. تعریف نام ماه‌ها برای نمایش زیباتر روی محور X
month_names = [
    'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
]

plt.figure(figsize=(12, 6))

# ۴. رسم روند برای هر فرد با استفاده از یک حلقه
for index, row in df.iterrows():
    # رسم خط و اختصاص دادن نام فرد به label برای نمایش در Legend
    plt.plot(month_names, row[income_cols], marker='o', label=row['Name'])

# ۵. شخصی‌سازی نمودار
plt.title('Monthly Income Trend per Person')
plt.xlabel('Months')
plt.ylabel('Income')

# ۶. نمایش راهنما (Legend) برای مشخص کردن هر خط مربوط به کیست
# bbox_to_anchor باعث می‌شود راهنما بیرون از نمودار قرار بگیرد تا روی خط‌ها نیفتد
plt.legend(title="Persons", bbox_to_anchor=(1.05, 1), loc='upper left')

plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()

# ۷. نمایش نمودار
plt.show()