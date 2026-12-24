import pandas as pd
import matplotlib.pyplot as plt
from dataclasses import dataclass

from pathlib import Path
import os

noDailyCosts = ['耐用', '长途', '饮食', '工作', '旅行', '其他', 'Major']
monthDays = {
        '01': 31, '03': 31, '05': 31, '07': 31, '08': 31, '10': 31, '12': 31,
        '04': 30, '06': 30, '09': 30, '11': 30, '02': 28
    }

@dataclass
class SingleRecord:
    timestamp: str = ''
    cost: float = 0.0
    category: str = ''
    detail: str = ''

def format2col(data1: str, data2: str, rowLen: int = 19) -> str:
    len1 = len(str(data1))
    len2 = len(str(data2))
    spaceNum = rowLen - len1 - len2
    row = str(data1) + ' ' * spaceNum + str(data2)
    return row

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

class Stats:
    def __init__(self, record_path: str, range=['202307','202601']):
        month_list: list[month] = []
        folder_path = Path(record_path)
        for file in folder_path.rglob('*.xlsx'):
            if file.is_file():  # Ensure we only print files, not subfolder names
                if 'Statistics2.xlsx' not in file.name and "~" not in file.name:
                    # print(file.stem)
                    _stem = file.stem if file.stem.isdigit() else -1
                    if range is not [] and (int(range[0]) <= int(_stem) <= int(range[-1])):
                        try:
                            _obj = month(file.resolve())
                            month_list.append(_obj)
                        except Exception as e:
                            print(e)
                    elif range is []:
                        try:
                            _obj = month(file.resolve())
                            month_list.append(_obj)
                        except Exception as e:
                            print(e)

        print(len(month_list))
        df_raw_rows = []
        self.AllCost = 0
        self.AllDailyCost = 0
        self.nrMonths = len(month_list)
        for month_record in month_list:
            _row = [month_record.name, month_record.totalCost, month_record.totalDailyCost, month_record.averageCost, month_record.averageDailyCost]
            df_raw_rows.append(_row)
            self.AllCost += month_record.totalCost_with_Major
            self.AllDailyCost += month_record.totalDailyCost

        self.AverageCost = self.AllCost / self.nrMonths
        self.AverageDailyCost = self.AllDailyCost / self.nrMonths

        col_list = ['name','totalCost','totalDailyCost','averageCost','averageDailyCost']
        self.df_months_stat: pd.DataFrame = pd.DataFrame(df_raw_rows, columns=col_list)
        # self.df_months_stat.set_index('Month')
        print(self.df_months_stat.head())
        print(self.AllCost, self.AllDailyCost, self.AverageCost, self.AverageDailyCost)
        pass

    def _plot(self):
        # Vertical Bar Chart comparing Sales and Expenses side-by-side
        self.df_months_stat.plot(x='name', y=['totalCost', 'totalDailyCost'], kind='bar')

        plt.title('Sales vs Expenses')
        plt.ylabel('Amount ($)')
        plt.show()

    def _test(self):
        self._plot()



def getAll():
    folder_path = Path(r'C:\Users\29455\Desktop\finance\record')

    # rglob('*') matches all files and subfolders recursively
    for file in folder_path.rglob('*.xlsx'):
        if file.is_file():  # Ensure we only print files, not subfolder names
            if 'Statistics2.xlsx' not in file.name and "~" not in file.name:
                # print(file.absolute)
                try:
                    _obj = month(file.resolve())
                    _obj.getReport(flgWriteReport=True)
                except Exception as e:
                    print(e)
                
                # print(f"File Name: {file.name}")
                # print(f"Full Path: {file}")
                # print("---")

if __name__ == '__main__':
    path = r'C:\Users\Aislinn Lee\Desktop\finance\record\202606.xlsx'
    # path = r'C:\Users\29455\Desktop\finance\record\2025\202505.xlsx'

    month_record = month(path)
    month_record.getReport()

    # getAll()

    # st = Stats(r'C:\Users\29455\Desktop\finance\record', range=['202307', '202605'])
    # st._test()

    # Load the Excel file
    # (Replace 'your_file.xlsx' with your actual file path)
    # df = pd.read_excel(path)

    # # Display the first 5 rows
    # print(df.head())

    # grouped_sums = df.groupby('Category')['Cost'].sum()
    # # print(grouped_sums)

    

