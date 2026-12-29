'''
cfg.py
'''

from dataclasses import dataclass

DATE_FORMAT = 'yyyymmdd'


@dataclass
class RecordLine: # A single row in your record
    timestamp: str = ''
    cost: float = 0.0
    category: str = ''
    month: int = 0
    day: int = 0
    year: int = 0
    detail: str = ''

@dataclass
class Timestamp:
    month: int = 0
    day: int = 0
    year: int = 0

# Table head of your record (e.g. monthly record)
record_key: dict = {
    'timestamp': 'Timestamp',   # required
    'category': 'Category',     # required
    'cost': 'Cost',             # required
    'month': '',
    'day': '',
    'year': '',
    'detail': '',
}
# Gross Income	Total	Net Income	Deposit Rate

income_key = {
    'gross_income': 'Gross Income',   # required
    'net_worth': 'Total',     # required
    'net_income': 'Net Income',             # required
    'savings_rate': 'Deposit Rate', 
}

noDailyCosts = ['耐用', '长途', '饮食', '工作', '旅行', '其他', 'Major']
monthDays = {
        '01': 31, '03': 31, '05': 31, '07': 31, '08': 31, '10': 31, '12': 31,
        '04': 30, '06': 30, '09': 30, '11': 30, '02': 28
    }