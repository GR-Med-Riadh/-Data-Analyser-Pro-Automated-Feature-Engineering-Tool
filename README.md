# 📊 Data Analyser Pro: Automated Feature Engineering Tool

**Data Analyser Pro** is an interactive web application built with **Streamlit**. It simplifies the data science workflow by providing an intuitive interface for data cleaning, statistical analysis, and automated feature engineering, specifically designed for time-series and structured datasets.

## 🚀 Key Features

### 1. Interactive Data Cleaning
- **Missing Value Management:** Choose between multiple strategies to handle NaNs: *Drop, Mean, Median,* or *Forward Fill*.
- **Instant Feedback:** Real-time tracking of rows affected by the cleaning process.

### 2. Automated Feature Engineering
- **Lag Generation:** Automatically create lagged features (1, 3, 6, 12, 24, 144 steps) for time-series forecasting.
- **Rolling Statistics:** Calculate moving averages, minimums, maximums, and standard deviations with customizable window sizes.
- **Target Selection:** Dynamically choose your target column for specialized processing.

### 3. Exploratory Data Analysis (EDA)
- **Data Preview:** Quick look at the top 10 rows of your dataset.
- **Statistical Summary:** View high-level metrics (Mean, Std, Min, Max) for all numerical columns.
- **Correlation Analysis:** Built-in Pearson correlation matrix to identify relationships between features.

## 🛠️ Technical Stack
- **Frontend:** Streamlit (Python-based Web Framework).
- **Data Processing:** Pandas & NumPy.
- **Visualization:** Correlation heatmaps and data tables.

## 💻 How to Run
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/data-analyser-pro.git](https://github.com/your-username/data-analyser-pro.git)
