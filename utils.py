'''
utils.py
'''


def format2col(data1: str, data2: str, rowLen: int = 19) -> str:
    len1 = len(str(data1))
    len2 = len(str(data2))
    spaceNum = rowLen - len1 - len2
    row = str(data1) + ' ' * spaceNum + str(data2)
    return row

def str2int(s):
    try:
        return int(s)
    except (ValueError, TypeError):
        return -1


# ============== ledger ==============
from cfg import Timestamp

def get_month(timestamp: str) -> int:
    return timestamp_split(timestamp).month

def get_day(timestamp: str) -> int:
    return timestamp_split(timestamp).day

def get_year(timestamp: str) -> int:
    return timestamp_split(timestamp).year

def timestamp_split(timestamp: str) -> Timestamp:
    timestamp = str(timestamp)
    ret = Timestamp()

    if len(timestamp) < 8:
        return ret
    ret.month = timestamp[4:6]
    ret.day = timestamp[6:8]
    ret.year = timestamp[0:4]

    return ret

if __name__ == '__main__':
    for i in range(0, 1000_000):
        ret = timestamp_split('20261224')
    print(ret)
