import sqlite3


conn = sqlite3.connect('data\jobs.csv')

import pandas as pd 

df = pd.read_sql('''SELECT * FROM;''', conn)
print(df)