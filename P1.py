import pandas as pd
import numpy as np

df = pd.read_csv("D:/تمرین هوش مصنوعی/data.csv")
print(df)
meanAge=df.Age.mean()
meanWeight=df.Weight.mean()
medianAge=df.Age.median()
medianWeight=df.Weight.median()

modHeight = df['Height'].mode()[0]
modGender = df['Gender'].mode()[0]
modEducation = df['Education'].mode()[0]

AgeRang=np.ptp(df.Age)
HeightRang=np.ptp(df.Height)
WeightRang=np.ptp(df.Weight)

Agevar=np.var(df.Age)
Heightvar=np.var(df.Height)
Weightvar=np.var(df.Weight)

Agestd=np.std(df.Age)
Heightstd=np.std(df.Height)
Weightstd=np.std(df.Weight)

Agequartiles=np.percentile(df.Age,[25,50,75])
Heightquartiles=np.percentile(df.Height,[25,50,75])
Weightquartiles=np.percentile(df.Weight,[25,50,75])

# ---IQR---
IQRAGE=((np.percentile(df.Age,75))-(np.percentile(df.Age,25)))
IQRHeight=((np.percentile(df.Height,75))-(np.percentile(df.Height,25)))
IQRWeight=((np.percentile(df.Weight,75))-(np.percentile(df.Weight,25)))


print(f"میانگین سن:{meanAge}" )
print(f"میانگین وزن:{meanWeight}" )
print(f"میانه سن:{medianAge}" )
print(f"میانه وزن:{medianWeight}" )
print(f"مدقد{modHeight}" )
print(f"مد جنسیت:{modGender}" )
print(f"مد مدرک تحصیلی:{modEducation}" )

print(f"بازه :{AgeRang}")
print(f"بازه :{HeightRang}")
print(f"بازه :{WeightRang}")

print(f"واریانس سن :{Agevar}")
print(f"واریانس قد :{Heightvar}")
print(f"واریانس وزن :{Weightvar}")

print(f"انحراف معیار سن :{Agestd}")
print(f"انحراف معیار قد :{Heightstd}")
print(f"انحراف معیار وزن :{Weightstd}")

print(f"چارکها سن :{Agequartiles}")
print(f"چارک ها قد :{Heightquartiles}")
print(f"چارک ها وزن :{Weightquartiles}")

print(f"IQR وزن :{IQRAGE}")
print(f"IQR  قد :{IQRHeight}")
print(f"IQR  وزن :{IQRWeight}")