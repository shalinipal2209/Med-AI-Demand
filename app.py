
import os
from flask import Flask, render_template
import pandas as pd
import joblib

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


model_path = os.path.join(BASE_DIR, "model.pkl")
model = joblib.load(model_path)



history_path = os.path.join(BASE_DIR, "history.pkl")
csv_path = os.path.join(BASE_DIR, "medicine_sales.csv")

if os.path.exists(history_path) and os.path.getsize(history_path) > 0:
    history = joblib.load(history_path)
else:
    history = pd.read_csv(csv_path)

history["date"] = pd.to_datetime(history["date"], errors="coerce")
history["price"] = pd.to_numeric(history["price"], errors="coerce")
history["units_sold"] = pd.to_numeric(
    history["units_sold"], errors="coerce"
)

history = history.dropna(subset=["date", "medicine", "units_sold"])
history = history.sort_values(["medicine", "date"])


inventory = {
    "Paracetamol": 180,
    "Metformin": 100,
    "Cetirizine": 80,
    "Amoxicillin": 60,
    "Ibuprofen": 120
}


def get_latest_price(medicine):

    med_history = history[
        history["medicine"] == medicine
    ].sort_values("date")

    valid_prices = med_history[
        med_history["price"].notna()
        & (med_history["price"] > 0)
    ]

    if valid_prices.empty:
        print(f"WARNING: No valid price found for {medicine}.")
        return 0.0

    return float(valid_prices.iloc[-1]["price"])


def predict_medicine(medicine):

    data = history[
        history["medicine"] == medicine
    ].sort_values("date")

    if len(data) < 7:
        raise ValueError(
            f"Not enough historical data for {medicine}. "
            "At least 7 records are required."
        )

    sales = data["units_sold"].tolist()

    price = get_latest_price(medicine)

    future_dates = pd.date_range(
        start=pd.Timestamp.today().normalize() + pd.Timedelta(days=1),
        periods=7,
        freq="D"
    )

    predictions = []

    for date in future_dates:

        features = pd.DataFrame([{
            "medicine": medicine,
            "month": date.month,
            "day_of_week": date.dayofweek,
            "price": price,
            "lag_1": sales[-1],
            "lag_7": sales[-7],
            "rolling_mean_7": sum(sales[-7:]) / 7
        }])

        prediction = model.predict(features)[0]

        prediction = max(0, round(float(prediction)))

        predictions.append(prediction)

        sales.append(prediction)

    return predictions


@app.route("/")
def home():

    medicines = []

    future_dates = pd.date_range(
        start=pd.Timestamp.today().normalize() + pd.Timedelta(days=1),
        periods=7,
        freq="D"
    )

    forecast_labels = [
        date.strftime("%b %d") for date in future_dates
    ]

    combined_forecast = [0] * 7
    forecast_series = {}

    total_inventory_value = 0
    total_reorder_cost = 0
    total_excess_value = 0

    high_risk_count = 0
    medium_risk_count = 0
    safe_count = 0

    for medicine, current_stock in inventory.items():

       
        daily_predictions = predict_medicine(medicine)

        for idx, value in enumerate(daily_predictions):
            combined_forecast[idx] += value

        forecast_series[medicine] = daily_predictions

        total_demand = sum(daily_predictions)

        unit_price = get_latest_price(medicine)

        safety_stock = round(total_demand * 0.20)

        target_stock = total_demand + safety_stock

        reorder_quantity = max(
            0,
            target_stock - current_stock
        )

       

        inventory_value = current_stock * unit_price

        reorder_cost = reorder_quantity * unit_price

        excess_units = max(
            0,
            current_stock - target_stock
        )

        excess_value = excess_units * unit_price

        total_inventory_value += inventory_value
        total_reorder_cost += reorder_cost
        total_excess_value += excess_value

        
        if current_stock < total_demand * 0.5:

            status = "HIGH RISK"
            high_risk_count += 1

        elif current_stock < total_demand:

            status = "MEDIUM RISK"
            medium_risk_count += 1

        else:

            status = "SAFE"
            safe_count += 1

        medicines.append({
            "name": medicine,
            "stock": current_stock,
            "demand": total_demand,
            "average": round(total_demand / 7, 1),
            "reorder": reorder_quantity,
            "unit_price": round(unit_price, 2),
            "reorder_cost": round(reorder_cost, 2),
            "status": status
        })

    
    total_inventory_value = round(total_inventory_value)
    total_reorder_cost = round(total_reorder_cost)
    total_excess_value = round(total_excess_value)

    
    potential_savings = round(total_excess_value * 0.30)

    
    print("\n========== MEDDEMAND AI ==========")

    print("Total Inventory Value:", total_inventory_value)
    print("Estimated Reorder Cost:", total_reorder_cost)
    print("Excess Inventory Value:", total_excess_value)
    print("Potential Capital Release:", potential_savings)

    print("\nMedicine Prices:")

    for medicine in inventory:
        print(medicine, "₹", get_latest_price(medicine))

    print("\nRisk Summary:")
    print("High Risk:", high_risk_count)
    print("Medium Risk:", medium_risk_count)
    print("Safe:", safe_count)

    print("=================================\n")

   
    forecast_data = {
        "All Medicines": combined_forecast,
        **forecast_series
    }

    

    return render_template(
        "index.html",
        medicines=medicines,

        total_inventory_value=total_inventory_value,
        total_reorder_cost=total_reorder_cost,
        total_excess_value=total_excess_value,
        potential_savings=potential_savings,

        forecast_labels=forecast_labels,
        forecast_data=forecast_data,

        high_risk_count=high_risk_count,
        medium_risk_count=medium_risk_count,
        safe_count=safe_count
    )


if __name__ == "__main__":
    app.run(debug=True)
