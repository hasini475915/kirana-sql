# Builds kirana.db from kirana.sql (your personal data file) and counts the rows.
import os
import sqlite3

if os.path.exists("kirana.db"):
    os.remove("kirana.db")          # start fresh every time

con = sqlite3.connect("kirana.db")
con.executescript(open("kirana.sql", encoding="utf-8").read())

for table in ["shop", "products", "customers", "sales", "sale_items"]:
    count = con.execute("SELECT COUNT(*) FROM " + table).fetchone()[0]
    print(table.ljust(12), count, "rows")

print("Shop type:", con.execute("SELECT shop_type FROM shop").fetchone()[0])
con.close()

