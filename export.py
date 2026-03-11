import csv

def export_to_csv(expenses, filename):
    #Rakstīšana
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Datums","Kategorija","summa","Apraksts"])
        for item in expenses:
                writer.writerow([
                    item["datums"],
                    item["kategorija"],
                    item["summa"],
                    item["apraksts"]
                ])