# IIoT Digital Twin Dashboard 🏭

## 🚀 Project Overview
This project simulates a **Real-Time Industrial Digital Twin** for a turbine system. It serves as a prototype for **SCADA** and **HMI (Human-Machine Interface)** systems, enabling operators to monitor critical metrics (Temperature, Vibration, Efficiency) and interact with the control loop.

## 🧠 Engineering Logic
Unlike static dashboards, this system runs a physics-based simulation:
* **Thermal Dynamics:** Temperature rises with Load (%) and decreases with Cooling Power (%).
* **Predictive Maintenance:** Vibration levels increase non-linearly when Load exceeds 80%, triggering automated anomaly alerts.
* **OEE Calculation:** Real-time Efficiency is calculated dynamically based on thermal stability and mechanical stress.

## 🛠 Tech Stack
* **Python 3.x**
* **Streamlit** (Frontend & WebSocket Management)
* **Plotly** (Interactive Industrial Charting)
* **Pandas** (Time-series Data Handling)

## 📸 Usage
1.  Install dependencies: `pip install -r requirements.txt`
2.  Run the control server: `streamlit run app.py`
3.  Use the **Sidebar** to simulate PLC inputs (Load/Cooling) and observe system reaction.