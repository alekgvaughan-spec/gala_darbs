import csv

def export_to_csv(expenses):
    #Rakstīšana
    with open("dati.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Datums","Kategorija","summa","Apraksts"])
        for item in expenses:
                writer.writerow([
                    item["datums"],
                    item["kategorija"],
                    item["summa"],
                    item["apraksts"]
                ])