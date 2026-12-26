

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#                           QUESTION 1: Student Exam Performance Analyzer

#  Create a class named StudentAnalyzer that manages exam scores for 50 students across 4 subjects (Math, Physics, Chemistry, English).


class studentAnalyzer:
    def __init__(self):
        self.subjects = ["Maths", "Physics", "Chemistry", "English"]
        self.scores = np.array([])
        self.df = pd.DataFrame()

    # 1. generate_scores(): Use NumPy to generate a 50x4 2D array of random integers between 35 and 100, and store it as an instance attribute. 
    def generate_scores(self):
        self.scores = np.array([
            [78, 85, 67, 92],
            [65, 72, 80, 75],
            [91, 88, 76, 85],
            [56, 68, 72, 81],
            [82, 79, 90, 88]
        ])
        print("Generated scores:")
        print(self.scores)

    # 2. create_dataframe(): Convert the NumPy array into a Pandas DataFrame with appropriate column names and student IDs (S001 to S050) as the index.

    def create_dataframe(self):
        student_ids = ["S001", "S002", "S003", "S004", "S005"]

        self.df = pd.DataFrame(self.scores, columns=self.subjects, index=student_ids)

        print("Student DataFrame:")
        print(self.df)

    # 3. calculate_metrics(): Add two new columns to the DataFrame: 'Total_Marks' and 'Percentage', and print the top 5 performing students.
    def calculate_metrics(self):
        self.df["Total_Marks"] = self.df[self.subjects].sum(axis=1)

        self.df["Percentage"] = (self.df["Total_Marks"] / 400) * 100

        print("Total Marks and Percentage:")
        print(self.df)

        top_students = self.df.sort_values(by="Percentage", ascending=False).head(5)

        print("Top 5 Performing Students:")
        print(top_students)

# 4. 4. subject_statistics(): Calculate and display the mean, median, and standard deviation for each subject using Pandas/NumPy.
    def subject_statistics(self):

        print("Mean of each subject:")
        print(self.df[self.subjects].mean())

        print("Median of each subject:")
        print(self.df[self.subjects].median())

        print("Standard deviation of each subject:")
        print(self.df[self.subjects].std())

# 5. plot_performance(): Use Matplotlib to create a bar chart comparing the average marks of each subject with proper labels and a title.
    def plot_performance(self):
        average_marks = self.df[self.subjects].mean()

        plt.bar(self.subjects, average_marks, color="skyblue")

        plt.xlabel("Subjects")
        plt.ylabel("Average Marks")
        plt.title("Average Marks of Each Subject")

        plt.show()

# Object creation
s1 = studentAnalyzer()

# s1.generate_scores()
# print(64 * "=")

# s1.create_dataframe()
# print(64 * "=")

# s1.calculate_metrics()

# s1.subject_statistics()
# print(64 * "=")

# s1.plot_performance()
# print(64 * "=")


#--------------------------------------------------------------------------------------------------

 #                     QUESTION 2: Retail Store Sales Tracker

#Create a class named RetailSales to analyze daily sales data for a store over 30 days across 3 product categories (Electronics, Clothing, Groceries).

class RetailSales:
    def __init__(self):
        self.categories = ["Electronics", "Clothing", "Groceries"]
        self.sales = np.array([])
        self.df = pd.DataFrame()

# 1. simulate_sales(): Use NumPy to generate a 30x3 matrix of random float values representing daily revenue (between 500.0 and 5000.0) rounded to 2 decimal places.

    def simulate_sales(self):
            self.sales = np.array([
            [4200.50, 2500.75, 1800.25],
            [2800.25, 3200.50, 2100.75],
            [4500.75, 1800.25, 3500.50],
            [3100.50, 2700.75, 2200.25],
            [4800.25, 3500.50, 2900.75]
            ])

            print("Daily Sales:")
            print(self.sales)
            print(64*"=")

# r1=RetailSales()
# r1.simulate_sales()

# 2. structure_data(): Load the data into a Pandas DataFrame with a 'Day' column (Day 1 to Day 30) and columns for the 3 categories.

    def create_dataframe(self):
        day_numbers = [f"Day {i}" for i in range(1, 6)]
        self.df = pd.DataFrame(self.sales, columns=self.categories, index=day_numbers)
        print("Retail Sales DataFrame:")
        print(self.df)

# r1 = RetailSales()

# r1.simulate_sales()
# r1.create_dataframe()
        
#3.filter_high_sales(): Filter and display all days where 'Electronics' sales exceeded 3500.0.

    def filter_high_sales(self):
         high_sales=self.df[self.df["Electronics"] > 3500.0]

         print("days with electronics sales more than 3500:")
         print(high_sales)
         print(64*"=")

# r1 = RetailSales()
# r1.simulate_sales()
# r1.create_dataframe()
# r1.filter_high_sales()

# 4. monthly_summary(): Compute the total monthly revenue per category and identify the highest-grossing category.

    def monthly_summary(self):
        total_revenue = self.df[self.categories].sum()

        print("Total Monthly Revenue:")
        print(total_revenue)

        highest_category = total_revenue.idxmax()

        print(f"Highest Grossing Category: {highest_category}")
        print(f"Highest Revenue: { total_revenue.max()}")

        print(64 * "=")

# r1 = RetailSales()
# r1.simulate_sales()
# r1.create_dataframe()
# r1.filter_high_sales()
# r1.monthly_summary()

# 5. visualize_trends(): Use Matplotlib to plot a multi-line graph showing the daily sales trend for all three categories over the 30 days.

    def visualize_trends(self):
        plt.figure(figsize=(10,20))
        plt.plot(self.df.index, self.df["Electronics"], label="Electronics", marker="o")

        plt.plot(self.df.index, self.df["Clothing"], label="Clothing", marker="o")

        plt.plot(self.df.index, self.df["Groceries"], label="Groceries", marker="o")

        plt.xlabel("Days")
        plt.ylabel("Sales Revenue")
        plt.title("Daily Sales Trends")

        plt.legend()
        plt.show()
        plt.close()

# r1 = RetailSales()
# r1.simulate_sales()
# r1.create_dataframe()
# r1.filter_high_sales()
# r1.monthly_summary()
# r1.visualize_trends()

#--------------------------------------------------------------------------------------------------------------------------------

#                 QUESTION 3: Weather & Temperature Monitoring System

#Create a class named WeatherStation to record and analyze daily minimum and maximum temperatures (in Celsius) for a city over 365 days.

class WeatherStation:
    def __init__(self):
        self.columns = ["Min_Temp", "Max_Temp"]
        self.temperatures = np.array([])
        self.df = pd.DataFrame()

# 1. generate_weather(): Use NumPy to create two 1D arrays of size 365: min_temp (uniformly distributed between 10 and 22) and max_temp (min_temp + random values between 5 and 15).

    def generate_weather(self):
        self.min_temp = np.array([18, 20, 17, 22, 19])

        self.max_temp = self.min_temp + np.array([10, 15, 8, 12, 5])

        print("Minimum Temperatures:")
        print(self.min_temp)

        print("Maximum Temperatures:")
        print(self.max_temp)

        print(64 * "=")

# w1 = WeatherStation()
# w1.generate_weather()

# 2. build_dataset(): Combine these arrays into a Pandas DataFrame with columns 'Day_of_Year', 'Min_Temp', and 'Max_Temp'.

    def build_datasets(self):
            
        days = [1, 2, 3, 4, 5]

        self.df = pd.DataFrame({
            "Day_of_Year": days,
            "Min_Temp": self.min_temp,
            "Max_Temp": self.max_temp
        })

        print("Weather Dataset:")
        print(self.df)
        print(64 * "=")

# w1 = WeatherStation()
# w1.generate_weather() 
# w1.build_datasets()

# 3. temp_fluctuation(): Add a column 'Temp_Range' (Max_Temp - Min_Temp) and find the day with the highest temperature fluctuation.

    def temp_fluction(self):
        self.df["Temp_Range"]=self.df["Max_Temp"]-self.df["Min_Temp"]

        print("Temperature Fluctuation:")
        print(self.df)

        highest_range = self.df["Temp_Range"].max()

        highest_day = self.df[self.df["Temp_Range"] == highest_range]

        print("Day with Highest Fluctuation:")
        print(highest_day)

        print(64 * "=")

# w1 = WeatherStation()
# w1.generate_weather()
# w1.build_datasets()
# w1.temp_fluction()

#4. extreme_weather_days(): Count and display how many days had a Max_Temp above 33°C and how many days had a Min_Temp below 12°C.

    def extreme_weather_days(self):
        count=0
        max_temp=self.df[self.df["Max_Temp"]>33]
        min_Temp=self.df[self.df["Min_Temp"]<12]

        print(f"days with max temp above 33 = {len(max_temp)}")
        print(f"days with min temp below 12 = {len(min_Temp)}")

# w1 = WeatherStation()
# w1.generate_weather()
# w1.build_datasets()
# w1.temp_fluction()
# w1.extreme_weather_days()

# 5. plot_distribution(): Use Matplotlib to create a histogram showing the frequency distribution of Max_Temp across the year.

    def plot_distribution(self):
        plt.figure(figsize=(10,7))
        plt.hist(self.df["Max_Temp"], bins=5, color='lightblue', edgecolor='black')
        plt.xlabel('Maximum Temperature (°C)')
        plt.ylabel('Frequency')
        plt.title('Frequency Distribution of Maximum Temperatures')
        plt.show()
        plt.close()

# w1 = WeatherStation()
# w1.generate_weather()
# w1.build_datasets()
# w1.temp_fluction()
# w1.extreme_weather_days()
# w1.plot_distribution()

# ------------------------------------------------------------------------------------------------------------------------------------

                #    QUESTION 4: Employee Payroll & Attendance System

# Create a class named PayrollSystem to manage employee data for 40 employees in a tech company.

#  1. init_employees(): Use NumPy to generate arrays for Employee IDs (101 to 140), Base Salaries (between 40,000 and 120,000), and Days Worked (between 18 and 26).

class PayrollSystem:
    def init_employees(self):
        self.emp_ids = np.array([101, 102, 103, 104, 105])

        self.base_salary = np.array([45000, 60000, 85000, 95000, 120000])

        self.days_worked = np.array([18, 22, 24, 20, 26])

        print(f"Employee IDs: {self.emp_ids}")
        print(f"Base Salaries: {self.base_salary}")
        print(f"Days Worked: {self.days_worked}")

        print(64 * "=")


# p1 = PayrollSystem()
# p1.init_employees()

# 2. create_records(): Store this information in a Pandas DataFrame and randomly assign each employee to one of 4 departments ('IT', 'HR', 'Sales', 'Marketing').

    def create_records(self):
        departments = ["IT", "HR", "Sales", "Marketing", "IT"]

        self.df = pd.DataFrame({
            "Employee_ID": self.emp_ids,
            "Base_Salary": self.base_salary,
            "Days_Worked": self.days_worked,
            "Department": departments
        })

        print("Employee Records:")
        print(self.df)
        print(64 * "=")

# p1= PayrollSystem()
# p1.init_employees()
# p1.create_records()

# 3. compute_net_pay(): Add a 'Bonus' column (10% of Base Salary if Days Worked >= 24, else 0) and a 'Net_Salary' column.

    def compute_net_pay(self):
        self.df["Bonus"] = np.where(
        self.df["Days_Worked"] >= 24,
        self.df["Base_Salary"] * 0.10,
            0
        )

        self.df["Net_Salary"] = self.df["Base_Salary"] + self.df["Bonus"]

        print("Employee Salary Details:")
        print(self.df)
        print(64 * "=")

# p1 = PayrollSystem()
# p1.init_employees()
# p1.create_records()
# p1.compute_net_pay()

# 4. department_expenses(): Group the DataFrame by 'Department' and calculate the total and average 'Net_Salary' for each department.

    def department_expenses(self):
        total_salary = self.df.groupby("Department")["Net_Salary"].sum()

        average_salary = self.df.groupby("Department")["Net_Salary"].mean()

        print("Department-wise Total Salary:")
        print(total_salary)

        print("Department-wise Average Salary:")
        print(average_salary)

        print(64 * "=")

# p1 = PayrollSystem()
# p1.init_employees()
# p1.create_records()
# p1.compute_net_pay()
# p1.department_expenses()

#5. visualize_salaries(): Use Matplotlib to draw a pie chart showing the proportion of total salary expenditure per department.

    def visualize_salaries(self):
        total_salary = self.df.groupby("Department")["Net_Salary"].sum()

        plt.figure(figsize=(8, 8))

        plt.pie(total_salary, labels=total_salary.index, autopct="%1.1f%%")

        plt.title("Department-wise Salary Expenditure")

        plt.show()
        plt.close()

# p1= PayrollSystem()
# p1.init_employees()
# p1.create_records()
# p1.compute_net_pay()
# p1.department_expenses()
# p1.visualize_salaries()


# -----------------------------------------------------------------------------------------------------------------------------------------

                            #   QUESTION 5: Stock Market Portfolio Simulator

# Create a class named StockPortfolio to track the closing prices of 4 tech stocks (AAPL, GOOGL, MSFT, AMZN) over 60 trading days.

class StockPortfolio:
    def __init__(self):
        self.columns = ["AAPL", "GOOGL", "MSFT", "AMZN"]
        self.prices = np.array([])
        self.df = pd.DataFrame()

#1. simulate_prices(): Use NumPy cumulative sum (np.cumsum) of random normal daily returns to simulate realistic price movements starting from a base price of 150 for each stock.

    def simulate_prices(self):
        daily_returns = np.array([
            [2, 3, -1, 4],
            [3, -2, 4, 2],
            [-4, 5, 2, -3],
            [5, 2, -3, 6],
            [2, -1, 5, 3]
        ])

        self.prices = 150 + np.cumsum(daily_returns, axis=0)

        print("Stock Closing Prices:")
        print(self.prices)
        print(64 * "=")

# s1=StockPortfolio()
# s1.simulate_prices()

#2.  to_dataframe(): Convert the 60x4 price matrix into a Pandas DataFrame indexed by Trading Day (1 to 60).

    def to_dataframe(self):
        trading_days = [1, 2, 3, 4, 5]

        self.df = pd.DataFrame(
            self.prices,
            columns=self.columns,
            index=trading_days
        )

        self.df.index.name = "Trading Day"

        print("Stock Price DataFrame:")
        print(self.df)
        print(64 * "=")

# s1 = StockPortfolio()
# s1.simulate_prices()
# s1.to_dataframe()

# 3.daily_returns(): Calculate the percentage daily return for each stock using Pandas .pct_change() and drop the first NaN row.

    def daily_returns(self):
        self.returns = self.df.pct_change() * 100

        self.returns = self.returns.dropna()

        print("Daily Percentage Returns:")
        print(self.returns)
        print(64 * "=")

# s1 = StockPortfolio()
# s1.simulate_prices()
# s1.to_dataframe()
# s1.daily_returns()

# 4.volatility_check(): Use NumPy/Pandas to compute the standard deviation (volatility) of daily returns for each stock and print the most volatile stock.

    def volatility_check(self):
        volatility = self.returns.std()

        print("Volatility of Each Stock:")
        print(volatility)

        print("Most Volatile Stock:", volatility.idxmax())
        print("Highest Volatility:", volatility.max())

        print(64 * "=")

# s1 = StockPortfolio()
# s1.simulate_prices()
# s1.to_dataframe()
# s1.daily_returns()
# s1.volatility_check()

# 5. plot_stocks(): Use Matplotlib to create a 2x2 grid of subplots, where each subplot displays the 60-day price history of one stock.

    def plot_stocks(self):
        plt.figure(figsize=(10, 8))

        plt.subplot(2, 2, 1)
        plt.plot(self.df.index, self.df["AAPL"], marker="o")
        plt.title("AAPL Stock")
        plt.xlabel("Trading Day")
        plt.ylabel("Closing Price")

        plt.subplot(2, 2, 2)
        plt.plot(self.df.index, self.df["GOOGL"], marker="o")
        plt.title("GOOGL Stock")
        plt.xlabel("Trading Day")
        plt.ylabel("Closing Price")

        plt.subplot(2, 2, 3)
        plt.plot(self.df.index, self.df["MSFT"], marker="o")
        plt.title("MSFT Stock")
        plt.xlabel("Trading Day")
        plt.ylabel("Closing Price")

        plt.subplot(2, 2, 4)
        plt.plot(self.df.index, self.df["AMZN"], marker="o")
        plt.title("AMZN Stock")
        plt.xlabel("Trading Day")
        plt.ylabel("Closing Price")

        plt.tight_layout()
        plt.show()
        plt.close()

s1 = StockPortfolio()
s1.simulate_prices()
s1.to_dataframe()
s1.daily_returns()
s1.volatility_check()
s1.plot_stocks()

#--------------------------------------------------------------------------------------------------------------------------------------------------

                    # QUESTION 6: Hospital Patient Vitals Monitor

class PatientMonitor:
    def __init__(self):
        self.columns = ["Age", "BMI", "Systolic_BP", "Heart_Rate"]
        self.metrics = np.array([])
        self.df = pd.DataFrame()

#1. generate_vitals(): Use NumPy to generate realistic synthetic arrays for 100 patients: Age (18-80), BMI (16.0-38.0), Systolic BP (90-180), and Heart Rate (55-115).

    def generate_vitals(self):
        self.age = np.array([22, 35, 48, 60, 75])

        self.bmi = np.array([19.5, 24.8, 28.5, 32.4, 26.7])

        self.systolic_bp = np.array([110, 120, 145, 160, 135])

        self.heart_rate = np.array([72, 85, 95, 105, 68])

        print("Age:", self.age)
        print("BMI:", self.bmi)
        print("Systolic BP:", self.systolic_bp)
        print("Heart Rate:", self.heart_rate)

        print(64 * "=")

# p1 = PatientMonitor()
# p1.generate_vitals()

# 2. load_records(): Assemble the arrays into a Pandas DataFrame with Patient IDs (P001 to P100).

    def load_records(self):
        patient_ids = ["P001", "P002", "P003", "P004", "P005"]

        self.df = pd.DataFrame({
            "Patient_ID": patient_ids,
            "Age": self.age,
            "BMI": self.bmi,
            "Systolic_BP": self.systolic_bp,
            "Heart_Rate": self.heart_rate
        })

        print("Patient Records:")
        print(self.df)
        print(64 * "=")

# p1 = PatientMonitor()
# p1.generate_vitals()
# p1.load_records()

# 3. risk_categorization(): Add a 'BP_Status' column using NumPy/Pandas logic: 'High' if Systolic BP >= 140, 'Elevated' if 120-139, and 'Normal' if < 120.

    def risk_categorization(self):
        self.df["BP_Status"] = np.where(
            self.df["Systolic_BP"] >= 140, "High",
            np.where(self.df["Systolic_BP"] >= 120,
                     "Elevated", "Normal")
        )

        print("Patient Risk Categorization:")
        print(self.df)
        print(64 * "=")

# p1 = PatientMonitor()
# p1.generate_vitals()
# p1.load_records()
# p1.risk_categorization()

# 4.correlation_analysis(): Compute and display the correlation matrix between Age, BMI, Systolic BP, and Heart Rate.

    def correlation_analysis(self):
        correlation = self.df[self.columns].corr()

        print("Correlation Matrix:")
        print(correlation)
        print(64 * "=")

# p1 = PatientMonitor()
# p1.generate_vitals()
# p1.load_records()
# p1.risk_categorization()
# p1.correlation_analysis()


#5. scatter_vitals(): Use Matplotlib to plot a scatter plot of 'BMI' vs 'Systolic BP', coloring the points differently based on 'BP_Status'.

    def scatter_vitals(self):
        normal = self.df[self.df["BP_Status"] == "Normal"]
        elevated = self.df[self.df["BP_Status"] == "Elevated"]
        high = self.df[self.df["BP_Status"] == "High"]

        plt.figure(figsize=(10, 6))

        plt.scatter(normal["BMI"], normal["Systolic_BP"],
                    color="green", label="Normal")

        plt.scatter(elevated["BMI"], elevated["Systolic_BP"],
                    color="orange", label="Elevated")

        plt.scatter(high["BMI"], high["Systolic_BP"],
                    color="red", label="High")

        plt.xlabel("BMI")
        plt.ylabel("Systolic BP")
        plt.title("BMI vs Systolic BP")
        plt.legend()
        plt.show()
        plt.close()

p1 = PatientMonitor()
p1.generate_vitals()
p1.load_records()
p1.risk_categorization()
p1.correlation_analysis()
p1.scatter_vitals()


# -----------------------------------------------------------------------------------------------------------------------------------------

                    #   QUESTION 7: E-Commerce Delivery Logistics Analyzer


#Create a class named LogisticsAnalyzer to evaluate delivery times (in hours) and shipping costs for 200 orders.

class LogisticsAnalyzer:
    def __init__(self):
        self.columns = ["Delivery_Time", "Shipping_Cost"]
        self.data = np.array([])
        self.df = pd.DataFrame()

#1. generate_orders(): Use NumPy to simulate Distance_km (5 to 500), Delivery_Time_hrs, and Shipping_Cost for 200 orders.

    def generate_orders(self):
        self.distance = np.array([25, 100, 250, 350, 480])

        self.delivery_time = np.array([2, 5, 12, 18, 26])

        self.shipping_cost = np.array([100, 250, 500, 750, 1000])

        print("Distance:", self.distance)
        print("Delivery Time:", self.delivery_time)
        print("Shipping Cost:", self.shipping_cost)

        print(64 * "=")

# l1 = LogisticsAnalyzer()
# l1.generate_orders()

# 2. build_table(): Store the data in a Pandas DataFrame and assign a 'Shipping_Mode' ('Express' or 'Standard') randomly to each order.

    def build_table(self):
        shipping_mode = ["Express", "Standard", "Express",
                         "Standard", "Standard"]

        self.df = pd.DataFrame({
            "Distance_km": self.distance,
            "Delivery_Time_hrs": self.delivery_time,
            "Shipping_Cost": self.shipping_cost,
            "Shipping_Mode": shipping_mode
        })

        print("Order Records:")
        print(self.df)
        print(64 * "=")

# l1 = LogisticsAnalyzer()
# l1.generate_orders()
# l1.build_table()

# 3. speed_efficiency(): Add a calculated column 'Avg_Speed_kmh' (Distance_km / Delivery_Time_hrs) and handle any infinite/NaN values if present.

    def speed_efficiency(self):
        self.df["Avg_Speed_kmh"] = (
            self.df["Distance_km"] / self.df["Delivery_Time_hrs"]
        )

        self.df["Avg_Speed_kmh"] = self.df["Avg_Speed_kmh"].replace(
            [np.inf, -np.inf], np.nan
        )

        self.df["Avg_Speed_kmh"] = self.df["Avg_Speed_kmh"].fillna(0)

        print("Average Speed:")
        print(self.df)
        print(64 * "=")

# l1 = LogisticsAnalyzer()
# l1.generate_orders()
# l1.build_table()
# l1.speed_efficiency()

#4. mode_comparison(): Compare 'Express' vs 'Standard' deliveries by grouping and finding average delivery time and average shipping cost.

    def mode_comparison(self):
        avg_time = self.df.groupby("Shipping_Mode")["Delivery_Time_hrs"].mean()

        avg_cost = self.df.groupby("Shipping_Mode")["Shipping_Cost"].mean()

        print("Average Delivery Time:")
        print(avg_time)

        print("Average Shipping Cost:")
        print(avg_cost)

        print(64 * "=")

# l1 = LogisticsAnalyzer()
# l1.generate_orders()
# l1.build_table()
# l1.speed_efficiency()
# l1.mode_comparison()

# 5.  plot_boxplot(): Use Matplotlib to create a box plot comparing the distribution of Delivery_Time_hrs between 'Express' and 'Standard' shipping modes.
    def plot_boxplot(self):
        express = self.df[self.df["Shipping_Mode"] == "Express"]
        standard = self.df[self.df["Shipping_Mode"] == "Standard"]

        plt.figure(figsize=(8, 6))

        plt.boxplot(
            [express["Delivery_Time_hrs"], standard["Delivery_Time_hrs"]],
            tick_labels=["Express", "Standard"]
        )

        plt.xlabel("Shipping Mode")
        plt.ylabel("Delivery Time (Hours)")
        plt.title("Delivery Time Comparison")

        plt.show()

l1 = LogisticsAnalyzer()
l1.generate_orders()
l1.build_table()
l1.speed_efficiency()
l1.mode_comparison()
l1.plot_boxplot()


# --------------------------------------------------------------------------------------------------------------------------

                            #    QUESTON 8 Fitness & Step Count Tracker
# Create a class named FitnessTracker to analyze a user's daily step count, calories burned, and active minutes over 12 weeks (84 days).

class FitnessTracker:

    def __init__(self):
        self.steps = np.array([])
        self.df = pd.DataFrame()

# simulate_activity(): Use NumPy to generate an array of daily steps (between 2,000 and 15,000) for 84 days.

    def simulate_activity(self):
        self.steps = np.array([
            5000, 7000, 8500, 10000, 6500, 12000, 9000
        ] * 12)

        print(self.steps)
# create_log(): Create a Pandas DataFrame with columns 'Day', 'Week' (1 to 12), and 'Steps'.
    def create_log(self):
        self.df = pd.DataFrame({
            'Day': np.arange(1, 85),
            'Week': np.repeat(np.arange(1, 13), 7),
            'Steps': self.steps
        })

        print(self.df)
# calculate_calories(): Add a 'Calories_Burned' column assuming 0.04 calories burned per step, and an 'Active_Minutes' column (Steps / 100).
    def calculate_calories(self):
        self.df['Calories_Burned'] = self.df['Steps'] * 0.04
        self.df['Active_Minutes'] = self.df['Steps'] / 100

        print(self.df)
# 4. weekly_goals(): Group by 'Week' to find total weekly steps, and list the weeks where the user achieved an average of at least 8,000 steps per day.

    def weekly_goals(self):
        weekly = self.df.groupby('Week')['Steps'].sum()

        print("Total Weekly Steps:")
        print(weekly)

        achieved = weekly[weekly >= 56000]

        print("Weeks Achieving Goal:")
        print(achieved)

# 5. plot_weekly_steps(): Use Matplotlib to create a bar chart of total steps per week, including a horizontal dashed line (axhline) indicating the 56,000-step weekly target.


    def plot_weekly_steps(self):
        weekly = self.df.groupby('Week')['Steps'].sum()

        plt.figure(figsize=(10, 5))
        plt.bar(weekly.index, weekly.values)

        plt.axhline(y=56000, color='red',
                    linestyle='--', label='Weekly Target')

        plt.xlabel('Week')
        plt.ylabel('Total Steps')
        plt.title('Weekly Step Count')
        plt.xticks(range(1, 13))
        plt.legend()
        plt.show()


obj = FitnessTracker()

obj.simulate_activity()
obj.create_log()
obj.calculate_calories()
obj.weekly_goals()
obj.plot_weekly_steps()

# ----------------------------------------------------------------------------------------------------------

                #   QUESTION 9: Agricultural Crop Yield Predictor

# Create a class named CropAnalyzer to study the relationship between rainfall (mm), fertilizer used (kg), and crop yield (tons) across 60 farm plots.

class CropAnalyzer:

    def __init__(self):
        self.rainfall = np.array([])
        self.fertilizer = np.array([])
        self.yield_tons = np.array([])
        self.df = pd.DataFrame()

 # 1.generate_farm_data(): Use NumPy to generate arrays for Rainfall (300 to 1200 mm) and Fertilizer (50 to 250 kg). Calculate Yield using a formula plus random noise.       
    def generate_farm_data(self):
        self.rainfall = np.linspace(300, 1200, 60)
        self.fertilizer = np.linspace(50, 250, 60)

        self.yield_tons = (self.rainfall * 0.005 +
                           self.fertilizer * 0.02)

        print("Rainfall:")
        print(self.rainfall)

        print("Fertilizer:")
        print(self.fertilizer)

        print("Yield:")
        print(self.yield_tons)

# 2. structure_farm_df(): Create a Pandas DataFrame with columns 'Plot_ID', 'Rainfall_mm', 'Fertilizer_kg', and 'Yield_tons'.
    def structure_farm_df(self):
        self.df = pd.DataFrame({
            'Plot_ID': np.arange(1, 61),
            'Rainfall_mm': self.rainfall,
            'Fertilizer_kg': self.fertilizer,
            'Yield_tons': self.yield_tons
        })

        print(self.df)
# 3. top_yielding_plots(): Sort the DataFrame by 'Yield_tons' in descending order and display the top 10 most productive plots.
    def top_yielding_plots(self):
        top = self.df.sort_values(
            by='Yield_tons', ascending=False
        ).head(10)

        print("Top 10 Yielding Plots:")
        print(top)
# 4. quartile_analysis(): Categorize 'Rainfall_mm' into 'Low', 'Medium', and 'High' using pd.qcut() and find the mean yield for each rainfall level.
    def quartile_analysis(self):
        self.df['Rainfall_Level'] = pd.qcut(
            self.df['Rainfall_mm'],
            q=3,
            labels=['Low', 'Medium', 'High']
        )

        result = self.df.groupby(
            'Rainfall_Level', observed=True
        )['Yield_tons'].mean()

        print("Average Yield by Rainfall Level:")
        print(result)
# 5. visualize_yield(): Use Matplotlib to create a side-by-side figure (1 row, 2 columns) showing scatter plots of Rainfall vs. Yield and Fertilizer vs. Yield. dont use randon and use self in class
    def visualize_yield(self):
        fig, ax = plt.subplots(1, 2, figsize=(12, 5))

        ax[0].scatter(
            self.df['Rainfall_mm'],
            self.df['Yield_tons']
        )
        ax[0].set_title('Rainfall vs Yield')
        ax[0].set_xlabel('Rainfall (mm)')
        ax[0].set_ylabel('Yield (tons)')

        ax[1].scatter(
            self.df['Fertilizer_kg'],
            self.df['Yield_tons']
        )
        ax[1].set_title('Fertilizer vs Yield')
        ax[1].set_xlabel('Fertilizer (kg)')
        ax[1].set_ylabel('Yield (tons)')

        plt.tight_layout()
        plt.show()


ob1 = CropAnalyzer()

# ob1.generate_farm_data()
# ob1.structure_farm_df()
# ob1.top_yielding_plots()
# ob1.quartile_analysis()
# ob1.visualize_yield()

#---------------------------------------------------------------------------------------------------------

#                      QUESTION 10: Movie Box Office & Ratings Dashboard

#Create a class named MovieAnalytics to analyze a dataset of 80 movies with budget, box office revenue, and audience ratings.

class MovieAnalytics:

    def __init__(self):
        self.budget = np.array([])
        self.revenue = np.array([])
        self.rating = np.array([])
        self.df = pd.DataFrame()

# 1. create_movie_data(): Use NumPy to generate Budget_Millions (5 to 200), Revenue_Millions (1 to 800), and Rating (1.0 to 10.0) for 80 movies.

    def create_movie_data(self):
        self.budget = np.linspace(5, 200, 80)
        self.revenue = np.linspace(1, 800, 80)
        self.rating = np.linspace(1.0, 10.0, 80)

        print("Budget:")
        print(self.budget)

        print("Revenue:")
        print(self.revenue)

        print("Rating:")
        print(self.rating)

# 
#2. build_movie_df(): Load the data into a Pandas DataFrame and assign genres ('Action', 'Comedy', 'Drama', 'Sci-Fi') randomly.

    def build_movie_df(self):
        genres = ['Action', 'Comedy', 'Drama', 'Sci-Fi']

        self.df = pd.DataFrame({
            'Movie_ID': np.arange(1, 81),
            'Budget_Millions': self.budget,
            'Revenue_Millions': self.revenue,
            'Rating': self.rating,
            'Genre': genres * 20
        })

        print(self.df)
# 3. profit_and_roi(): Add 'Profit_Millions' (Revenue - Budget) and 'ROI_Percent' ((Profit / Budget) * 100) columns, then filter out flop movies (Profit < 0).
    def profit_and_roi(self):
        self.df['Profit_Millions'] = (
            self.df['Revenue_Millions'] -
            self.df['Budget_Millions']
        )

        self.df['ROI_Percent'] = (
            self.df['Profit_Millions'] /
            self.df['Budget_Millions']
        ) * 100

        flop = self.df[self.df['Profit_Millions'] < 0]

        print("Flop Movies:")
        print(flop)
# 4. genre_performance(): Group by 'Genre' to find the average Rating and total Profit for each genre.
    def genre_performance(self):
        result = self.df.groupby('Genre').agg({
            'Rating': 'mean',
            'Profit_Millions': 'sum'
        })

        print("Genre Performance:")
        print(result)
# 5. plot_dashboard(): Use Matplotlib to create a horizontal bar chart showing total Profit by Genre, sorted from highest to lowest profit.
    def plot_dashboard(self):
        profit = self.df.groupby('Genre')['Profit_Millions'].sum()

        profit = profit.sort_values(ascending=False)

        plt.figure(figsize=(10, 5))
        plt.barh(profit.index, profit.values)

        plt.xlabel('Total Profit (Millions)')
        plt.ylabel('Genre')
        plt.title('Total Profit by Genre')

        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.show()


m1= MovieAnalytics()

# m1.create_movie_data()
# m1.build_movie_df()
# m1.profit_and_roi()
# m1.genre_performance()
# m1.plot_dashboard()

