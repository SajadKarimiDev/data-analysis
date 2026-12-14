import pandas as pd
import re

# خواندن فایل
factors = pd.read_excel('booksfactor.xlsx' , header=1)

#======================================================
# نرمال سازی داده ها
#======================================================
def normalize(text):

    text = str(text)
    text = text.replace("ي", "ی")
    text = text.replace("ك", "ک")
    text = text.replace("\u200c", "")
    text = re.sub(r"\s+", "", text)

    return text

def detect_brand(text):

    matches = []

    for brand, aliases in brands.items():

        patterns = [brand] + aliases

        if any(pattern in text for pattern in patterns):
            matches.append(brand)

    if len(matches) == 1:
        return matches[0]

    elif len(matches) > 1:
        return "نیاز به بررسی"

    return None

columns = ['کالا' , 'کد کالا' , 'شماره فاکتور' , 'تاریخ' , 'تعداد' , 'مجموع']
brands = {
            'فتحی':[],
            'پویش':[],
            'خیلیسبز':['سبزخیلی'],
            'الگو':[],
            'گاج':[],
            'مبتکران':[],
            'کاهه':[],
            'دوکاج':[],
            'مهروماه':['ماهومهر'],
            'اندیشمند':[],
            'قلمچی':[],
            'جویامجد':[],
            'منتشران':[],
            'خطسفید':[],
            'ساد':[],
            'قدیانی':[],
            'نوینطلایی':[],
            'فرزانگان':[],
            'نارنجی':[]
}

factors = factors[columns]

factors["normalized"] = factors["کالا"].apply(normalize)
factors["برند"] = factors["normalized"].apply(detect_brand)
factors = factors[factors["برند"].notna()].copy()
factors["تعداد"] = pd.to_numeric(
    factors["تعداد"].astype(str)
    .str.replace("عدد", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip(),
    errors="coerce"
)
factors = factors[factors["تعداد"] != 0].copy()

factors["مجموع"] = pd.to_numeric(
    factors["مجموع"].astype(str)
    .str.replace("﷼", "", regex=False)
    .str.replace("ریال", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip(),
    errors="coerce"
)

months = {
    '01':'فروردین',
    '02':'اردیبهشت',
    '03':'خرداد',
    '04':'تیر',
    '05':'مرداد',
    '06':'شهریور',
    '07':'مهر',
    '08':'آبان',
    '09':'آذر',
    '10':'دی',
    '11':'بهمن',
    '12':'اسفند'
}

factors['ماه'] = factors['تاریخ'].str[5:7].map(months)

factors.groupby('ماه')

factors.to_excel('resalut.xlsx' , index=False) 