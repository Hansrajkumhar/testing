import gspread
import pandas as pd
import json

# def gc():
local_json = "C:/Users/Hanshraj/Downloads/PYTHON/gleaming-glass-394303-a32a50e54159.json"
gcred = gspread.service_account(filename = local_json)
sp =gcred.open("BTS_10_NEW")
ws = sp.worksheet("FR3")
# return ws

# def dp(ws):
values = ws.get_all_values()
df = pd.DataFrame(values)
df = df.iloc[0]
# df = df.drop(columns=df.colums[14:21], axis=1)
    # return df

# gc = gc()
# res = dp(gc)
# res
df