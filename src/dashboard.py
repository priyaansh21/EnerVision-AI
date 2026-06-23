import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error


# ==================================================
# ENERVISION AI
# Intelligent Energy Analytics & Forecasting Dashboard
# ==================================================

model = None
data = None
r2 = 0
mae = 0
future_predictions = []


# ==================================================
# CLOCK
# ==================================================

def update_time():
    current_time = datetime.now().strftime(
        "%d-%m-%Y   %H:%M:%S"
    )
    time_label.config(text=current_time)
    root.after(1000, update_time)


# ==================================================
# LOAD & TRAIN
# ==================================================

def train_model():
    global data, model, r2, mae

    try:

        data = pd.read_csv(
            "../dataset/energy_consumption.csv"
        )

        X = data[['Day']]
        y = data['Energy_Consumed']

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42
        )

        model = LinearRegression()

        model.fit(
            X_train,
            y_train
        )

        y_pred = model.predict(X_test)

        r2 = r2_score(
            y_test,
            y_pred
        )

        mae = mean_absolute_error(
            y_test,
            y_pred
        )

        accuracy_label.config(
            text=f"Model Accuracy (R²): {r2:.4f}"
        )

        error_label.config(
            text=f"Mean Absolute Error: {mae:.2f}"
        )

        load_statistics()

        messagebox.showinfo(
            "Success",
            "Model Trained Successfully"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


# ==================================================
# STATISTICS
# ==================================================

def load_statistics():

    if data is None:
        return

    stats_text.delete(
        "1.0",
        tk.END
    )

    total_records = len(data)

    avg_energy = data[
        'Energy_Consumed'
    ].mean()

    max_energy = data[
        'Energy_Consumed'
    ].max()

    min_energy = data[
        'Energy_Consumed'
    ].min()

    stats_text.insert(
        tk.END,
        f"""
DATASET STATISTICS

Total Records : {total_records}

Average Energy : {avg_energy:.2f}

Maximum Energy : {max_energy}

Minimum Energy : {min_energy}

Model Accuracy : {r2:.4f}
"""
    )


# ==================================================
# FUTURE PREDICTIONS
# ==================================================

def predict_future():

    global future_predictions

    if model is None:

        messagebox.showwarning(
            "Warning",
            "Train Model First"
        )

        return

    future_days = np.array(
        [[31], [32], [33], [34], [35]]
    )

    future_predictions = model.predict(
        future_days
    )

    prediction_text.delete(
        "1.0",
        tk.END
    )

    prediction_text.insert(
        tk.END,
        "FUTURE FORECAST\n\n"
    )

    total = 0

    for day, pred in zip(
        range(31, 36),
        future_predictions
    ):

        prediction_text.insert(
            tk.END,
            f"Day {day}: {pred:.2f} Units\n"
        )

        total += pred

    avg = total / 5

    cost = avg * 8

    carbon = avg * 0.82

    prediction_text.insert(
        tk.END,
        "\n--------------------------\n"
    )

    prediction_text.insert(
        tk.END,
        f"Average Usage : {avg:.2f}\n"
    )

    prediction_text.insert(
        tk.END,
        f"Estimated Cost : ₹{cost:.2f}\n"
    )

    prediction_text.insert(
        tk.END,
        f"CO₂ Emission : {carbon:.2f} kg\n"
    )


# ==================================================
# CUSTOM DAY PREDICTION
# ==================================================

def custom_prediction():

    if model is None:

        messagebox.showwarning(
            "Warning",
            "Train Model First"
        )

        return

    try:

        day = int(
            day_entry.get()
        )

        prediction = model.predict(
            pd.DataFrame(
                {"Day": [day]}
            )
        )[0]

        if prediction < 200:
            status = "LOW"

        elif prediction < 300:
            status = "MEDIUM"

        else:
            status = "HIGH"

        cost = prediction * 8

        carbon = prediction * 0.82

        messagebox.showinfo(
            "Prediction Result",
            f"""
Day : {day}

Predicted Energy :
{prediction:.2f} Units

Consumption Status :
{status}

Estimated Cost :
₹{cost:.2f}

CO₂ Emission :
{carbon:.2f} kg
"""
        )

    except:
        messagebox.showerror(
            "Error",
            "Enter Valid Day"
        )


# ==================================================
# GRAPH
# ==================================================

def show_graph():

    if model is None:
        return

    X = data[['Day']]
    y = data['Energy_Consumed']

    plt.figure(
        figsize=(8, 5)
    )

    plt.scatter(
        X,
        y,
        label="Actual Data"
    )

    plt.plot(
        X,
        model.predict(X),
        linewidth=2
    )

    plt.title(
        "Energy Consumption Prediction"
    )

    plt.xlabel(
        "Day"
    )

    plt.ylabel(
        "Energy Consumed"
    )

    plt.grid(True)

    plt.legend()

    plt.show()


# ==================================================
# AI RECOMMENDATION
# ==================================================

def generate_recommendation():

    if len(future_predictions) == 0:

        messagebox.showwarning(
            "Warning",
            "Predict Future Usage First"
        )

        return

    avg = np.mean(
        future_predictions
    )

    recommendation_text.delete(
        "1.0",
        tk.END
    )

    recommendation_text.insert(
        tk.END,
        "AI ENERGY RECOMMENDATIONS\n\n"
    )

    if avg > 300:

        recommendation_text.insert(
            tk.END,
            """
High Consumption Detected

Recommendations:

• Switch to LED lighting

• Turn off idle appliances

• Use smart power strips

• Shift heavy loads to off-peak hours

• Install rooftop solar panels

• Monitor appliance efficiency

• Use smart meters

• Reduce standby power consumption
"""
        )

    else:

        recommendation_text.insert(
            tk.END,
            """
Consumption is within optimal range.

Current usage pattern is efficient.
"""
        )


# ==================================================
# REPORT
# ==================================================

def generate_report():

    if model is None:
        return

    with open(
        "Energy_Report.txt",
        "w"
    ) as file:

        file.write(
            "ENERVISION AI REPORT\n\n"
        )

        file.write(
            f"Accuracy : {r2:.4f}\n"
        )

        file.write(
            f"MAE : {mae:.2f}\n\n"
        )

        if len(future_predictions):

            for day, pred in zip(
                range(31, 36),
                future_predictions
            ):

                file.write(
                    f"Day {day}: {pred:.2f} Units\n"
                )

        file.write(
            "\nGenerated by EnerVision AI Dashboard"
        )

    messagebox.showinfo(
        "Success",
        "Energy_Report.txt Generated"
    )


# ==================================================
# GUI
# ==================================================

root = tk.Tk()

root.title(
    "EnerVision AI"
)

root.geometry(
    "1300x750"
)

root.configure(
    bg="#eef3f8"
)

title = tk.Label(
    root,
    text="EnerVision AI",
    font=(
        "Arial",
        28,
        "bold"
    ),
    bg="#eef3f8"
)

title.pack(
    pady=5
)

subtitle = tk.Label(
    root,
    text="Intelligent Energy Analytics & Forecasting Dashboard",
    font=(
        "Arial",
        13
    ),
    bg="#eef3f8"
)

subtitle.pack()

time_label = tk.Label(
    root,
    font=("Arial", 11),
    bg="#eef3f8"
)

time_label.pack(
    pady=5
)

update_time()

accuracy_label = tk.Label(
    root,
    text="Model Accuracy : Not Trained",
    font=("Arial", 12)
)

accuracy_label.pack()

error_label = tk.Label(
    root,
    text="Mean Error : N/A",
    font=("Arial", 12)
)

error_label.pack()

# Buttons

button_frame = tk.Frame(
    root,
    bg="#eef3f8"
)

button_frame.pack(
    pady=10
)

ttk.Button(
    button_frame,
    text="Train Model",
    command=train_model
).grid(row=0, column=0, padx=8)

ttk.Button(
    button_frame,
    text="Predict Future",
    command=predict_future
).grid(row=0, column=1, padx=8)

ttk.Button(
    button_frame,
    text="Show Graph",
    command=show_graph
).grid(row=0, column=2, padx=8)

ttk.Button(
    button_frame,
    text="AI Recommendation",
    command=generate_recommendation
).grid(row=0, column=3, padx=8)

ttk.Button(
    button_frame,
    text="Generate Report",
    command=generate_report
).grid(row=0, column=4, padx=8)

# Custom Prediction

custom_frame = tk.Frame(
    root,
    bg="#eef3f8"
)

custom_frame.pack(
    pady=10
)

tk.Label(
    custom_frame,
    text="Enter Future Day:",
    bg="#eef3f8"
).grid(row=0, column=0)

day_entry = tk.Entry(
    custom_frame,
    width=10
)

day_entry.grid(
    row=0,
    column=1,
    padx=5
)

ttk.Button(
    custom_frame,
    text="Predict Day",
    command=custom_prediction
).grid(
    row=0,
    column=2,
    padx=5
)

# Main Frames

left_frame = tk.LabelFrame(
    root,
    text="Statistics"
)

left_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

stats_text = tk.Text(
    left_frame,
    font=("Consolas", 11)
)

stats_text.pack(
    fill="both",
    expand=True
)

center_frame = tk.LabelFrame(
    root,
    text="Prediction Dashboard"
)

center_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

prediction_text = tk.Text(
    center_frame,
    font=("Consolas", 11)
)

prediction_text.pack(
    fill="both",
    expand=True
)

right_frame = tk.LabelFrame(
    root,
    text="AI Recommendations"
)

right_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

recommendation_text = tk.Text(
    right_frame,
    font=("Consolas", 11)
)

recommendation_text.pack(
    fill="both",
    expand=True
)

root.mainloop()