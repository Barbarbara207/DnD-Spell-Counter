import pandas as pd
import json

# Legge file Excel
df = pd.read_excel("dnd_5e_spells.xlsx")

# Ordina per nome le spell
df = df.sort_values(by= "name")

spells = {}

for _, row in df.iterrows():
    name = str(row["name"]).lower()

    spells[name] = {
        "school": str(row["school"]),
        "level": int(row["level"]),
        "ritual": str(row["ritual"])
    }

# Salva JSON
with open("dnd_5e_spells.json", "w") as f:
    json.dump(spells, f, indent=2)

print("Excel file successfully converted!")