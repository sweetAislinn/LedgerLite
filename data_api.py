'''
data_api.py

Gather date from local files
'''

from pathlib import Path
import pandas as pd
from tqdm import tqdm

from monthly_record import MonthRecord

'''
p = Path("data/example.txt")

p.name       # "example.txt"
p.stem       # "example"
p.suffix     # ".txt"
p.parent     # "data"
p.parents    # sequence of parent directories
p.exists()   # True or False
p.is_file()  # True if it is a file
p.is_dir()   # True if it is a directory
'''

def gather_files(folder: str, file_type: list[str], flg_recursive=True) -> list[Path]:
    """
    Collect files matching the given extensions.

    Args:
        folder: Root directory to search.
        file_type: List of extensions, e.g. [".txt", ".csv"].
                   Extensions without a leading dot are normalized.
        flg_recursive: Whether to search subdirectories recursively.

    Returns:
        List of matching file paths.
    """
    root = Path(folder)

    if not root.exists():
        raise FileNotFoundError(f"Folder does not exist: {root}")

    if not root.is_dir():
        raise NotADirectoryError(f"Not a directory: {root}")

    # Normalize extensions to lowercase and ensure they start with "."
    extensions = {
        ext.lower() if ext.startswith(".") else f".{ext.lower()}"
        for ext in file_type
    }

    if flg_recursive:
        candidates = root.rglob("*")
    else:
        candidates = root.glob("*")

    return [
        path
        for path in candidates
        if path.is_file()
        and path.suffix.lower() in extensions
    ]

def df_save_local(df: pd.DataFrame, file_name: str) -> None:
    # df.to_parquet(file_name)
    df.to_feather(file_name)
    return

def df_load_local(file_name: str) -> pd.DataFrame:
    return pd.read_feather(file_name)

def get_excel_data(folder: str) -> list[pd.DataFrame]:
    '''
        Gather data from a folder and save the df locally
        Args:
            path: the folder
    '''
    ret = []
    ls_excel = gather_files(folder, ['xlsx'])
    for excel in tqdm(ls_excel):
        if excel.stem.isdigit():
            try:
                _m = MonthRecord(excel)
                # print(_m.name, _m.sum)
                ret.append(_m.df)
            except:
                pass
    return ret

def gather_data(folder: str, file_name: str) -> None:
    '''
    Gather data from a folder and save the df locally
    Args:
        path: the folder
    '''
    ls = get_excel_data(folder)
    df = pd.concat(ls, axis=0, ignore_index=True)
    try:
        df["dayOfWeek"] = df["dayOfWeek"].astype(str)
        df["month"] = df["month"].astype(str)
        df["day"] = df["day"].astype(str)
        df["year"] = df["year"].astype(str)
        df["timestamp"] = df["timestamp"].astype(str)
    except Exception as e:
        print(f"gather_data Erorr: {e}")

    # bad = df[pd.to_numeric(df["dayOfWeek"], errors="coerce").isna()]
    # print(bad)

    df_save_local(df=df, file_name=file_name)
    return

# --------- Pandas DataFrame ---------
def df_groupsum(df: pd.DataFrame, group_names: dict[str, list], col_to_sum: str) -> int | float:
    """
    Sum col_to_sum for rows matching the provided group filters.

    group_names structure:
    {
        "category": ["A", "B"],
        "region": ["East", "West"]
    }

    Rows must match all filters, and a column must contain any value
    in its corresponding list.
    """
    if col_to_sum not in df.columns:
        raise ValueError(f"Column not found: {col_to_sum}")

    mask = pd.Series(True, index=df.index)

    for col_name, values in group_names.items():
        if col_name not in df.columns:
            raise ValueError(f"Group column not found: {col_name}")

        mask &= df[col_name].isin(values)

    return df.loc[mask, col_to_sum].sum()

def df_groupby_multi_cols(df: pd.DataFrame, col_names: list[str]):
    """
    Group a DataFrame by multiple columns without modifying the original DataFrame.

    Args:
        df: Input DataFrame.
        col_names: List of column names used as group keys.

    Returns:
        A pandas DataFrameGroupBy object.
    """
    missing_cols = [col for col in col_names if col not in df.columns]

    if missing_cols:
        raise KeyError(f"Columns not found in DataFrame: {missing_cols}")

    if not col_names:
        raise ValueError("col_names cannot be empty")

    # groupby does not modify df.
    # Copying avoids accidental changes if the caller later modifies the grouped result.
    return df.copy().groupby(col_names, dropna=False)

def demo():
    path = r'C:\Users\Aislinn Lee\Desktop\finance\record\202606.xlsx'
#     df = pd.DataFrame({
#     "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112],
#     "category": [
#         "Electronics", "Electronics", "Home", "Home",
#         "Electronics", "Clothing", "Clothing", "Home",
#         "Electronics", "Clothing", "Home", "Electronics"
#     ],
#     "region": [
#         "East", "West", "East", "North",
#         "South", "East", "West", "South",
#         "North", "East", "West", "East"
#     ],
#     "salesperson": [
#         "Alice", "Bob", "Alice", "Carol",
#         "Bob", "Alice", "Carol", "Bob",
#         "Alice", "Carol", "Alice", "Bob"
#     ],
#     "quantity": [3, 5, 2, 4, 1, 6, 2, 3, 4, 5, 1, 2],
#     "amount": [300, 500, 120, 280, 150, 180, 90, 210, 400, 250, 110, 200],
# })
#     result = df_groupsum(
#         df,
#         {
#             "category": ["A", "B"],
#             "region": ["East"]
#         }
#     )
#     print(result)  # 15

    df = MonthRecord(path).df
    # print(df)
    # print(df)
    result = df_groupsum(
            df,
            {
                "category": ["食材", "餐厅"],
                # "region": ["East"]
            },
            'cost'
        )
    print(result)


#     groups = df_groupby_multi_cols(
#     df,
#     ["category", "region"]
# )

#     summary = (
#         groups[["quantity", "amount"]]
#         .sum()
#         .reset_index()
#     )

#     print(summary)

    return


if __name__ == '__main__':
    path = r'record'

    # ls = gather_files(path, file_type=['xlsx'])
    # print(len(ls))
    # for i in range(0, 5):
    #     print(ls[i])

    # get_excel_data(path)

    # demo()

    gather_data(path, r"./arch/data.feather")
    df = df_load_local(r"./arch/data.feather")
    print(df.head())



