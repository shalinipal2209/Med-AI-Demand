# Med-AI-Demand
AI-Powered Medicine Demand Forecasting & Inventory Optimization
Predict. Prevent. Optimize.
MedDemand AI is a machine learning-based healthcare inventory management system designed to help pharmacies and hospitals forecast medicine demand, identify potential stock shortages and optimize procurement decisions.
The system uses a Random Forest Regression model to predict medicine demand for the next 7 days and provides actionable inventory insights through an interactive web dashboard built using Flask.

# PROBLEM STATEMENT

Pharmacies and hospitals often struggle with medicine inventory management due to unpredictable demand, inefficient stock monitoring and delayed procurement decisions.
Insufficient stock can lead to medicine shortages and treatment delays, while excessive inventory can increase operational costs and result in medicine wastage due to expiry.
Traditional inventory management approaches often depend on historical records and manual estimations, making accurate demand prediction difficult.

# KEY FEATURES
1. AI-Powered Demand Forecasting

. Uses a Random Forest Regression model.

. Predicts medicine demand for the upcoming 7 days.

. Uses historical medicine sales and engineered features.

. Helps anticipate future inventory requirements.

2. Smart Inventory Management

. Monitors available medicine stock.

. Identifies high-risk, medium-risk and safe inventory levels.

. Calculates suggested reorder quantities.
. Supports better inventory planning.

3. Intelligent Stock Alerts

. Identifies medicines at potential risk of shortage.

. Highlights inventory requiring attention.

. Helps users take proactive procurement decisions.

4. Price Analysis

. Provides medicine price information for procurement analysis.

. Supports comparison of medicine costs.

. Helps identify potential cost optimization opportunities.

5. Economic impact Analysis

. Estimates current inventory value.

. Calculates estimated reorder costs.

. Identifies excess inventory value.

. Provides illustrative potential savings estimates.

6. Interactive Dashboard

. Displays important inventory KPIs.

. Visualizes medicine demand forecasts.

. Provides searchable medicine inventory.

. Presents stock alerts and financial insights in one interface.

# Technology Stack
1. Python: Core programming language
2. Flask: Backend web framework
3. Scikit-Learn:  Machine learning
4. Random Forest Regression: Medicine demand prediction
5. Joblib: Saving and loading the trained model
6. HTML: Dashboard structure
7. CSS: Dashboard styling

# Machine Learning Approach
MedDemand AI uses a Random Forest Regression algorithm to estimate future medicine demand.

Input Features

. Medicine name

. Month

. Day of the week

. Medicine price

. Previous day's sales 

. Sales from seven days earlier 

. Seven-day rolling average sales

Prediction Process

. Historical medicine sales data is collected.

. Data is cleaned and prepared using Pandas.

.  Time-based features and lag features are generated.

. A Random Forest Regression model is trained using Scikit-learn.

. The trained model is saved using Joblib.

. Flask loads the trained model and generates future demand predictions.

. Forecast results are used to support inventory and procurement recommendations.

# Installation and Setup
Step 1: Clone the Repository

Step 2: Navigate to the Project Folder

Step 3: Install Dependencies

Step 4: Generate Dataset 

Step 5: Train the Machine Learning Model 

Step 6: Run the Application

Step 7: Open the Dashboard

# Expected Outcomes
MedDemand AI aims to:

. Improve medicine demand planning.

. Identify potential stock shortages earlier.

. Reduce unnecessary overstocking.

. Support more informed procurement decisions.

. Improve inventory visibility.

. Help optimize healthcare inventory expenditure.

# Real-World Impact

By helping pharmacies and hospitals anticipate demand and monitor inventory risks, MedDemand AI demonstrates how machine learning can support better resource utilization, more efficient procurement planning and improved medicine availability.

# Future Enhancements

. Real-time pharmacy inventory integration.

. Live supplier price comparison.

. Medicine expiry and batch tracking.

. Advanced forecasting models such as XGBoost and LSTM.

. Automated procurement notifications.

. Multi-pharmacy inventory management.

. Cloud deployment and database integration.

Forecast accuracy evaluation and model monitoring.
   
