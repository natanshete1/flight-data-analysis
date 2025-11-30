import argparse
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import sys

# הגדרת שם ה-DB (חייב להיות זהה למה שיצרנו בשלב הקודם)
DB_NAME = 'flights_data.db'


class FlightAnalyzer:
    def __init__(self, db_name):
        """Initialize connection to DB"""
        self.engine = create_engine(f'sqlite:///{db_name}')
        self.df = None

    def load_data(self, airline_filter=None):
        """Load data from SQL with optional filtering"""
        print("Loading data from database...")
        query = "SELECT * FROM flights"

        # אם המשתמש ביקש חברת תעופה ספציפית, נסנן כבר ב-SQL (יעיל יותר)
        if airline_filter:
            query += f" WHERE AIRLINE = '{airline_filter}'"

        self.df = pd.read_sql(query, self.engine)
        print(f"Data loaded! Rows: {len(self.df)}")

    def clean_data(self):
        """
        Data Cleaning:
        1. Remove duplicates
        2. Fill missing values
        """
        print("\n--- Cleaning Data ---")
        initial_rows = len(self.df)

        # מחיקת כפילויות
        self.df.drop_duplicates(inplace=True)

        # מילוי ערכים חסרים (למשל באיחור, אם אין ערך נניח שזה 0)
        # DEPARTURE_DELAY הוא עמודה קריטית
        self.df['DEPARTURE_DELAY'] = self.df['DEPARTURE_DELAY'].fillna(0)

        cleaned_rows = len(self.df)
        print(f"Removed {initial_rows - cleaned_rows} duplicates/rows.")
        print("Filled missing values in DEPARTURE_DELAY with 0.")

    def analyze_delays(self):
        """Textual Analysis Summary"""
        print("\n--- Analysis Summary ---")

        # חישוב ממוצע איחורים לפי חברת תעופה
        avg_delay = self.df.groupby('AIRLINE')['DEPARTURE_DELAY'].mean().sort_values(ascending=False)

        print("Top 5 Airlines with highest average departure delay:")
        print(avg_delay.head(5))

        print("\nTotal Flights in dataset:", len(self.df))

        # דוגמה לשימוש במניפולציה מתקדמת - אחוז הטיסות שיצאו בזמן (איחור <= 0)
        on_time = self.df[self.df['DEPARTURE_DELAY'] <= 0]
        on_time_pct = (len(on_time) / len(self.df)) * 100
        print(f"On-time performance: {on_time_pct:.2f}% of flights departed on time or early.")

    def visualize_delays(self):
        """Create a chart using Plotly"""
        print("\n--- Generating Chart ---")

        # נכין דאטה קטן לגרף כדי שיהיה ברור
        # נראה את ממוצע האיחורים לפי חברת תעופה
        chart_data = self.df.groupby('AIRLINE')['DEPARTURE_DELAY'].mean().reset_index()

        fig = px.bar(chart_data,
                     x='AIRLINE',
                     y='DEPARTURE_DELAY',
                     title='Average Departure Delay by Airline',
                     labels={'DEPARTURE_DELAY': 'Avg Delay (Minutes)', 'AIRLINE': 'Airline Code'},
                     color='DEPARTURE_DELAY',
                     color_continuous_scale='Redor')  # צבעים חמים לאיחורים גבוהים

        fig.show()


def main():
    # הגדרת ה-CLI באמצעות argparse
    parser = argparse.ArgumentParser(description="Flight Data Analysis Tool")

    # הוספת ארגומנטים (פקודות שהמשתמש יכול להקליד)
    parser.add_argument('--action', type=str, required=True,
                        choices=['summary', 'chart', 'full'],
                        help="Choose action: 'summary' for text, 'chart' for graph, 'full' for both")

    parser.add_argument('--airline', type=str, required=False,
                        help="Filter data by Airline code (e.g., UA, AA, DL)")

    args = parser.parse_args()

    # הרצת הלוגיקה
    analyzer = FlightAnalyzer(DB_NAME)

    # טעינת הנתונים (עם סינון אם המשתמש ביקש)
    try:
        analyzer.load_data(args.airline)
    except Exception as e:
        print(f"Error connecting to DB: {e}")
        return

    # ניקוי הנתונים (תמיד קורה)
    analyzer.clean_data()

    # ביצוע הפעולה שנבחרה
    if args.action in ['summary', 'full']:
        analyzer.analyze_delays()

    if args.action in ['chart', 'full']:
        analyzer.visualize_delays()


if __name__ == "__main__":
    main()