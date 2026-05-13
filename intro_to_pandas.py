import pandas as pd
import numpy as np
# series erstellen
ser = pd.Series([10, 20, 30, 40], index=["A", "B", "C", "D"])
print(ser)

# zugriff auf Werte
print(ser["B"])  # ausgabe: 20

# DataFrame erstellen
daten = {
    "Name": ["Anna", "Max", "Lukas"],
    "Alter": [25, 30, 40],
    "Beruf": ["Entwickler", "Busfahrer", "Student"]
}
df = pd.DataFrame(daten)

df["Alter_quadrat"] = np.square(df["Alter"])
print(df)
