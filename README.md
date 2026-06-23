# ⚡ EnerVision AI

## Intelligent Energy Analytics & Forecasting Dashboard

EnerVision AI is an AI-powered Energy Consumption Prediction and Analytics Dashboard developed using Python, Machine Learning, and Data Analytics.

The system predicts future energy consumption using Linear Regression, estimates electricity costs, calculates carbon emissions, and provides intelligent recommendations for energy optimization.

---

## 🚀 Features

- 📊 Interactive GUI Dashboard
- 🤖 Linear Regression-Based Prediction
- 📈 Energy Consumption Visualization
- 🔮 Future Energy Forecasting
- 📅 Custom Day Prediction
- 💰 Electricity Cost Estimation
- 🌱 Carbon Footprint Analysis
- 🧠 AI-Based Recommendations
- 📝 Automatic Report Generation
- 📋 Dataset Statistics Dashboard

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Tkinter

---

## 📂 Project Structure

```text
Smart_Energy_Prediction
│
├── dataset
│   └── energy_consumption.csv
│
├── src
│   └── dashboard.py
│
├── Energy_Report.txt
├── README.md
│
└── screenshots
    ├── dashboard.png
    ├── prediction.png
    ├── graph.png
    └── recommendations.png
```

---

## 📋 Dataset Format

```csv
Day,Energy_Consumed
1,120
2,130
3,125
4,140
5,150
6,155
7,160
8,170
9,175
10,180
```

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/enervision-ai.git
```

Navigate into the project:

```bash
cd enervision-ai
```

Install required libraries:

```bash
pip install pandas numpy matplotlib scikit-learn
```

---

## ▶ Running the Application

Navigate to source folder:

```bash
cd src
```

Run:

```bash
py dashboard.py
```

or

```bash
python dashboard.py
```

---

## 🤖 Machine Learning Model

### Linear Regression

The system uses Linear Regression to predict future energy consumption based on historical energy usage.

Formula:

```text
Y = mX + c
```

Where:

- Y = Predicted Energy Consumption
- X = Day Number
- m = Slope
- c = Intercept

---

## 📊 Sample Prediction Results

| Day | Predicted Energy (Units) |
|------|-------------------------|
| 31 | 324.00 |
| 32 | 330.81 |
| 33 | 337.62 |
| 34 | 344.43 |
| 35 | 351.25 |

---

## 📈 Performance Metrics

```text
R² Score : 0.9962
Mean Absolute Error : 2.41
```

---

## 🌍 Applications

- Smart Homes
- Smart Buildings
- Energy Monitoring Systems
- Smart Cities
- Utility Companies
- Industrial Energy Management
- Sustainability Monitoring

---

## 🔮 Future Scope

- IoT Sensor Integration
- Smart Meter Connectivity
- Cloud Deployment
- Mobile App Development
- Deep Learning Models
- Real-Time Monitoring
- Renewable Energy Forecasting

---

## 📸 Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Prediction Results

![Prediction](screenshots/prediction.png)

### Energy Graph

![Graph](screenshots/graph.png)

### AI Recommendations

![Recommendations](screenshots/recommendations.png)

---

## 👨‍💻 Author

**Priyaansh Jaiswal**

B.Tech Computer Science & Engineering

RV University

---

## 📜 License

This project is developed for academic and educational purposes as part of the AI for Internet of Things (AI2113) Mini Project.
