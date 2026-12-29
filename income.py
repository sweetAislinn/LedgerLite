'''
income.py
'''

import pandas as pd
from pathlib import Path
from cfg import income_key

class IncomeStat:
    def __init__(self, path: str, sheet_name=''):
            self.name = Path(path).stem

            if sheet_name == '':
                df = pd.read_excel(path)
            else:
                df = pd.read_excel(path, sheet_name=sheet_name)
            

            try:
                df = df.rename(columns={
                    income_key['gross_income']: 'gross_income', 
                    income_key['net_worth']: 'net_worth', 
                    income_key['net_income']: 'net_income', 
                    income_key['savings_rate']: 'savings_rate', 
                })

                # print(df.columns)
            except Exception as e:
                print(f"Error {self.name} {e}")

            try:
                # df['month'] = df['timestamp'].apply(get_month)
                # df['day'] = df['timestamp'].apply(get_day)
                # df['year'] = df['timestamp'].apply(get_year)
                self.df_month = df.dropna(subset=['time'])
                # self.sum = self.df_month['cost'].sum()
            except Exception as e:
                print(f"Error {self.name} {e}")
            self.df = df
            pass


if __name__ == '__main__':
    path = r'C:\Users\Aislinn Lee\Desktop\finance\record\Statistics2.xlsx'

    # ls = gather_files(path, file_type=['xlsx'])
    # print(len(ls))
    # for i in range(0, 5):
    #     print(ls[i])

    # get_excel_data(path)
    st = IncomeStat(path=path)
    print(st.df.head())
    

