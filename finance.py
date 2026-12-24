# -*- coding: utf-8 -*-
"""
Created on Mon Dec  9 08:59:10 2024

@author: ALZ1WX
"""
import os
import openpyxl
import openpyxl.utils

noDailyCosts = ['耐用', '长途', '饮食', '工作', '旅行', '其他']
monthDays = {
        '01': 31, '03': 31, '05': 31, '07': 31, '08': 31, '10': 31, '12': 31,
        '04': 30, '06': 30, '09': 30, '11': 30, '02': 28
    }

def float2f(f: float) -> str:
    return format(f, '.2f')

def format2col(data1: str, data2: str, rowLen: int = 19) -> str:
    len1 = len(str(data1))
    len2 = len(str(data2))
    spaceNum = rowLen - len1 - len2
    row = str(data1) + ' ' * spaceNum + str(data2)
    return row

class finance:
    
    def __init__(self, excel_path):
        wb = openpyxl.load_workbook(excel_path)
        self.workbook = wb
        sheet = wb.active
        rowNum = sheet.max_row
        
        self.name = os.path.basename(excel_path).split('.')[0]
        self.month = self.name[-2:]
        self.totalDays = monthDays[self.month]
        print(self.month)
        
        self.data = []
        self.totalCost = 0
        self.totalDailyCost = 0
        self.totalNonDailyCost = 0
        self.totalCostByCat = {}
        for row in range(2, rowNum):
            time = sheet.cell(row, 1).value
            if time == None:
                continue
            try:
                cat = sheet.cell(row, 5).value
                cost = float( sheet.cell(row, 4).value )
                
                _temp = {'time': time, 'cat': cat, 'cost': cost}
                self.data.append(_temp)
                self.totalCost += cost
                
                if cat in self.totalCostByCat.keys():
                    self.totalCostByCat[cat] += cost
                else:
                    self.totalCostByCat[cat] = cost
                    
                if cat not in noDailyCosts:
                    self.totalDailyCost += cost
                else:
                    self.totalNonDailyCost += cost
            except:
                # print(f'Error in {row}')
                pass
        
        self.costByCatPercentage = {}
        for cat, cost in self.totalCostByCat.items():
            self.costByCatPercentage[cat] = str(float2f( float(cost) /  self.totalCost * 100)) + '%'
            
        self.averageCost = float2f(self.totalCost / self.totalDays)
        self.averageDailyCost = float2f(self.totalDailyCost / self.totalDays)
        
        self.totalCost = float2f(self.totalCost)
        self.totalDailyCost = float2f(self.totalDailyCost)
        
        print(self.totalCost, self.totalDailyCost, self.totalNonDailyCost)
        # print(self.data)
        # print(self.totalCost)
        print(self.totalCostByCat)
        
        _temp = sorted(self.costByCatPercentage.items(), key = lambda x: float(x[1][:-1]),reverse = True)
        self.costByCatPercentage = dict(_temp)
        print(self.costByCatPercentage)
        # print(sum(self.totalCostByCat.values()))
        # for item in self.__dict__:
        #     print(item)
        # end init
        
    def getReport(self) -> str:
        res = ''
        res += f'{self.name}  {self.totalDays} days in total\n\n'
        res += 'Total Cost: {}\nTotal Daily Cost: {}\n' . format(self.totalCost, self.totalDailyCost)
        res += 'Average Cost: {}\nAverage Daily Cost: {}\n' . format(self.averageCost, self.averageDailyCost)
        res += '\nCost by Category:\n'
        for cat in self.costByCatPercentage.keys():
            line = format2col(self.totalCostByCat[cat], self.costByCatPercentage[cat])
            res += '    {}  {}\n' . format(cat, line)
        
        print(res)
        return res


if __name__ == '__main__':
    file = '202412'
    obj = finance( file.join(['./','.xlsx']) )
    _t = obj.getReport()
    with open('./report/' + file + '.txt', 'w') as f:
        f.write(_t)