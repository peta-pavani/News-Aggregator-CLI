import json
import csv
import pandas as pd


def export_csv():

    with open("news.json") as f:
        data = json.load(f)

    with open("news.csv","w",newline='',encoding='utf8') as file:

        writer = csv.DictWriter(
            file,
            fieldnames=data[0].keys()
        )

        writer.writeheader()

        writer.writerows(data)

    print("CSV Exported")


def export_excel():

    with open("news.json") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    df.to_excel("news.xlsx",index=False)

    print("Excel Exported")