import pandas as pd
import numpy as np

np.random.seed(42)

medicines = {
    "Paracetamol": 50,
    "Metformin": 30,
    "Cetirizine": 25,
    "Amoxicillin": 20,
    "Ibuprofen": 35
}


end_date = pd.Timestamp.today().normalize()

start_date = end_date - pd.Timedelta(days=364)

dates = pd.date_range(
    start=start_date,
    end=end_date,
    freq="D"
)


data = []

for medicine, base_demand in medicines.items():

    for date in dates:

        seasonal_factor = 1 + 0.25 * np.sin(
            2 * np.pi * date.dayofyear / 365
        )

        weekly_factor = 1.15 if date.dayofweek in [5, 6] else 1

        demand = (
            base_demand
            * seasonal_factor
            * weekly_factor
            + np.random.normal(0, 5)
        )

        sales = max(0, int(demand))

        data.append({
            "date": date,
            "medicine": medicine,
            "price": np.random.randint(10, 100),
            "units_sold": sales,
            "stock_available": np.random.randint(50, 500)
        })

df = pd.DataFrame(data)

df.to_csv("medicine_sales.csv", index=False)

print("Medicine dataset generated successfully!")
print(df.head())

