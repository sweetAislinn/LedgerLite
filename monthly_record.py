import pandas as pd
# import matplotlib.pyplot as plt
# from dataclasses import dataclass

from pathlib import Path
import os
import time

start = time.perf_counter()

from cfg import record_key, noDailyCosts, monthDays
from cfg import RecordLine as SingleRecord
from utils import format2col, get_day, get_month, get_year

# @dataclass
# class SingleRecord:
#     timestamp: str = ''
#     cost: float = 0.0
#     category: str = ''
#     detail: str = ''

class MonthRecord:
    def __init__(self, path: str, sheet_name=''):
            self.name = Path(path).stem

            if sheet_name == '':
                df = pd.read_excel(path)
            else:
                df = pd.read_excel(path, sheet_name=sheet_name)
            
            df = df.loc[:, ~df.columns.astype(str).str.startswith("Unnamed:")]
            try:
                # Rename the column names to standard names
                df = df.rename(columns={
                    record_key['timestamp']: 'timestamp', 
                    record_key['category']: 'category', 
                    record_key['cost']: 'cost', 
                })
                # print(df.columns)
            except Exception as e:
                print(f"Error {self.name} {e}")

            try:
                df['month'] = df['timestamp'].apply(get_month)
                df['day'] = df['timestamp'].apply(get_day)
                df['year'] = df['timestamp'].apply(get_year)
                df = df.dropna(subset=['timestamp'])
                self.sum = df['cost'].sum()

                df["timestamp"] = df["timestamp"].astype(int)
            except Exception as e:
                print(f"Error {self.name} {e}")
            self.df = df
            pass

class month:
    def __init__(self, path: str):
        self.totalDailyCost = 0

        df = pd.read_excel(path)

        grouped_sums = df.groupby('Category')['Cost'].sum()
        grouped_sums = grouped_sums.sort_values(ascending=False)
        self.totalCost = grouped_sums.sum() - (grouped_sums.get('Major', default=0))
        self.totalCost_with_Major = grouped_sums.sum()
        # print(self.totalCost)
        # print(grouped_sums.keys())
        # print(grouped_sums.items())
        for key, value in grouped_sums.items():
            if key not in noDailyCosts:
                self.totalDailyCost += value
        # print(self.totalDailyCost)

        # print(grouped_sums)

        path_obj = Path(path)

        self.name = path_obj.stem
        _month = self.name[-2:]
        self.totalDays = monthDays[_month]
        # print(_month)

        self.averageCost = self.totalCost / self.totalDays
        self.averageDailyCost = self.totalDailyCost / self.totalDays
        self.totalCostByCat = dict(grouped_sums)
        self.costByCatPercentage = grouped_sums.apply(lambda x: x / self.totalCost )
        self.grouped_sums = grouped_sums
        pass

    def getReport(self, flgWriteReport: bool=True) -> str:
        res = ''
        res += f'{self.name}  {self.totalDays} days in total\n\n'
        res += f'Total Cost: {self.totalCost:.1f}\nTotal Daily Cost: {self.totalDailyCost:.1f}\n'
        res += f'Average Cost: {self.averageCost:.1f}\nAverage Daily Cost: {self.averageDailyCost:.1f}\n'
        # res += 'Total Cost: {.1f}\nTotal Daily Cost: {.1f}\n' . format(self.totalCost, self.totalDailyCost)
        # res += 'Average Cost: {}\nAverage Daily Cost: {}\n' . format(self.averageCost, self.averageDailyCost)
        res += '\nCost by Category:\n'
        for cat in self.costByCatPercentage.keys():
            line = format2col(f'{self.totalCostByCat[cat]:.1f}', f'{self.costByCatPercentage[cat]*100:.1f}%')
            # res += r'    {}  {}\n'
            res += '    {}  {}\n' . format(cat, line)
        
        print(res)

        if flgWriteReport:
            os.makedirs('./report/', exist_ok=True)
            with open('./report/' + self.name + '.txt', 'w', encoding='utf-8') as f:
                f.write(res)
        return res

if __name__ == '__main__':
    path = r'C:\Users\Aislinn Lee\Desktop\finance\record\202606.xlsx'
    # path = r'C:\Users\29455\Desktop\finance\record\2025\202505.xlsx'

    # month_record = month(path)
    # month_record.getReport()

    m = MonthRecord(path)
    print(m.df.columns, m.sum)
    print(len(m.df))
    print(m.df.head())

    # for row in m.df_month.iterrows():
    #     print(row)


end = time.perf_counter()
elapsed = end - start

print(f"Runtime: {elapsed:.6f} seconds")