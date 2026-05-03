import pandas as pd
import json

# Legge il file Excel
df = pd.read_excel("dnd_5e_spells.xlsx")

spells = {}

for _, row in df.iterrows():
    name = str(row["name"]).lower()

    #TODO: da migliorare aggiungendo cose + ordina spell in ordine alfabetico
    spells[name] = {
        "school": str(row["school"]),
        "level": int(row["level"]),
        "concentration": str(row["concentration"]).lower() in ["true", "yes", "1"]
    }

# Salva JSON
with open("spells.json", "w") as f:
    json.dump(spells, f, indent=2)

print("Excel file successfully converted!")