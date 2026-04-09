import sqlite3
import pandas as pd
database = 'database.sqlite'
conn = sqlite3.connect(database)
print("opened data succesfully")
tables = pd.read_sql("""SELECT *
FROM sqlite_master
WHERE type='table';""", conn)
print(tables)
matches = pd.read_sql("""SELECT *
FROM Match;""" , conn)
print(matches.head())
# Get the Average Win Margin of all the winning teams for Season 9
avg_win=pd.read_sql("""SELECT AVG(Win_Margin), Match_Winner
FROM Match
WHERE Season_Id == 9
GROUP BY Match_Winner
ORDER BY AVG(Win_Margin);""", conn)
print(avg_win)