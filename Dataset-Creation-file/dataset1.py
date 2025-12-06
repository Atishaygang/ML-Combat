import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
N_ROWS = 650
START_DATE = datetime(2024, 1, 1)

# Define categorical options
TIME_SLOTS = ['breakfast', 'lunch', 'snacks', 'dinner']
DAY_OF_WEEK = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
WEATHER = ['hot', 'cold']
ITEM_CATEGORIES = ['main', 'sides', 'drinks']
STOCK_AVAILABLE = ['full', 'limited']

# Define food items by category
FOOD_ITEMS = {
    'main': ['Butter Chicken', 'Paneer Tikka', 'Biryani', 'Veg Thali', 'Chicken Curry', 
             'Fish Fry', 'Egg Curry', 'Dal Makhani', 'Chole Bhature', 'Pizza'],
    'sides': ['Garlic Naan', 'Plain Rice', 'Jeera Rice', 'Roti', 'Salad', 
              'Papad', 'Raita', 'French Fries', 'Soup', 'Bread Rolls'],
    'drinks': ['Masala Chai', 'Coffee', 'Lassi', 'Cold Coffee', 'Fresh Lime', 
               'Buttermilk', 'Soft Drink', 'Mineral Water', 'Fruit Juice', 'Milkshake']
}

# Price ranges for items (item_name: (min_price, max_price))
PRICE_RANGES = {
    # Main courses
    'Butter Chicken': (180, 220), 'Paneer Tikka': (160, 190), 'Biryani': (150, 180),
    'Veg Thali': (120, 150), 'Chicken Curry': (160, 190), 'Fish Fry': (140, 170),
    'Egg Curry': (90, 120), 'Dal Makhani': (110, 140), 'Chole Bhature': (80, 110),
    'Pizza': (200, 250),
    
    # Sides
    'Garlic Naan': (30, 50), 'Plain Rice': (60, 80), 'Jeera Rice': (70, 90),
    'Roti': (10, 20), 'Salad': (40, 60), 'Papad': (10, 15), 'Raita': (30, 40),
    'French Fries': (60, 80), 'Soup': (50, 70), 'Bread Rolls': (30, 50),
    
    # Drinks
    'Masala Chai': (15, 25), 'Coffee': (20, 30), 'Lassi': (40, 60),
    'Cold Coffee': (50, 70), 'Fresh Lime': (30, 40), 'Buttermilk': (20, 30),
    'Soft Drink': (30, 40), 'Mineral Water': (20, 25), 'Fruit Juice': (40, 60),
    'Milkshake': (60, 80)
}

# Base demand patterns
BASE_DEMAND = {
    'breakfast': {'main': 20, 'sides': 30, 'drinks': 40},
    'lunch': {'main': 80, 'sides': 60, 'drinks': 50},
    'snacks': {'main': 30, 'sides': 40, 'drinks': 45},
    'dinner': {'main': 70, 'sides': 50, 'drinks': 40}
}

# Day of week multipliers
DAY_MULTIPLIER = {
    'Monday': 0.9, 'Tuesday': 0.95, 'Wednesday': 1.0,
    'Thursday': 1.05, 'Friday': 1.2, 'Saturday': 1.3, 'Sunday': 1.1
}

# Weather patterns (item_category: {weather: multiplier})
WEATHER_MULTIPLIER = {
    'main': {'hot': 0.9, 'cold': 1.1},
    'sides': {'hot': 1.0, 'cold': 1.0},
    'drinks': {'hot': 1.2, 'cold': 0.8}
}

# Generate dates
dates = [START_DATE + timedelta(days=i) for i in range(N_ROWS // 10)]

# Initialize data storage
data = []

# Generate data
current_date = START_DATE
demand_history = {}  # Store past demands for calculations

for i in range(N_ROWS):
    # Date
    if i % 10 == 0:
        current_date = dates[i // 10]
    
    # Basic features
    day = current_date.strftime('%A')
    time_slot = random.choice(TIME_SLOTS)
    item_category = random.choice(ITEM_CATEGORIES)
    item_name = random.choice(FOOD_ITEMS[item_category])
    weather = random.choice(WEATHER)
    temperature = random.randint(15, 35) if weather == 'hot' else random.randint(5, 20)
    
    # Binary features
    holiday = random.choices([0, 1], weights=[0.9, 0.1])[0]
    festival_week = random.choices([0, 1], weights=[0.85, 0.15])[0]
    exam_week = random.choices([0, 1], weights=[0.8, 0.2])[0]
    special_event_on_campus = random.choices([0, 1], weights=[0.95, 0.05])[0]
    
    # Stock availability
    stock_available = random.choices(STOCK_AVAILABLE, weights=[0.85, 0.15])[0]
    
    # Price
    min_price, max_price = PRICE_RANGES[item_name]
    price = random.uniform(min_price, max_price)
    
    # Calculate base demand
    base = BASE_DEMAND[time_slot][item_category]
    
    # Apply multipliers
    demand = base * DAY_MULTIPLIER[day]
    demand *= WEATHER_MULTIPLIER[item_category][weather]
    
    # Apply binary feature multipliers
    if holiday: demand *= 1.3
    if festival_week: demand *= 1.4
    if exam_week: demand *= (1.5 if time_slot in ['lunch', 'dinner'] else 0.8)
    if special_event_on_campus: demand *= 1.6
    if stock_available == 'limited': demand *= 0.7
    
    # Price effect (simple linear)
    price_effect = 1 - ((price - min_price) / (max_price - min_price)) * 0.3
    demand *= price_effect
    
    # Temperature effect
    if item_category == 'drinks':
        if weather == 'hot':
            demand *= (1 + (temperature - 20) / 100)
        else:
            demand *= (1 - (20 - temperature) / 100)
    
    # Add randomness
    demand *= random.uniform(0.9, 1.1)
    demand = max(1, int(demand))
    
    # Generate past demands
    past_1_day_demand = max(1, int(demand * random.uniform(0.8, 1.2)))
    past_7_day_avg_demand = max(1, int(demand * random.uniform(0.9, 1.1)))
    
    # Create row
    row = {
        'date': current_date,
        'day_of_week': day,
        'time_slot': time_slot,
        'item_name': item_name,
        'item_category': item_category,
        'weather': weather,
        'temperature': temperature,
        'price': round(price, 2),
        'past_1_day_demand': past_1_day_demand,
        'past_7_day_avg_demand': past_7_day_avg_demand,
        'demand': demand,  # This is the target variable
        'holiday': holiday,
        'festival_week': festival_week,
        'exam_week': exam_week,
        'special_event_on_campus': special_event_on_campus,
        'stock_available': stock_available
    }
    
    data.append(row)
    
    # Store in history for future reference
    key = f"{current_date.strftime('%Y-%m-%d')}_{time_slot}_{item_name}"
    demand_history[key] = demand

# Create DataFrame
df = pd.DataFrame(data)

# Reorder columns as per specification
columns_order = [
    'date', 'day_of_week', 'time_slot', 'item_name', 'item_category',
    'weather', 'temperature', 'price', 'past_1_day_demand', 
    'past_7_day_avg_demand', 'holiday', 'festival_week', 'exam_week',
    'special_event_on_campus', 'stock_available', 'demand'
]
df = df[columns_order]

# Display dataset info
print("=" * 60)
print("DATASET 1 – Demand History Dataset")
print("=" * 60)
print(f"Total Rows: {len(df)}")
print(f"Date Range: {df['date'].min().date()} to {df['date'].max().date()}")
print(f"Unique Days: {df['date'].nunique()}")
print(f"Unique Items: {df['item_name'].nunique()}")
print("\n" + "=" * 60)
print("DATASET PREVIEW:")
print("=" * 60)
print(df.head(10))
print("\n" + "=" * 60)
print("DATASET SUMMARY:")
print("=" * 60)
print(df.info())
print("\n" + "=" * 60)
print("COLUMN DESCRIPTIONS:")
print("=" * 60)
for col in df.columns:
    print(f"• {col}: {df[col].dtype}")

print("\n" + "=" * 60)
print("STATISTICAL SUMMARY:")
print("=" * 60)
print(df[['temperature', 'price', 'past_1_day_demand', 'past_7_day_avg_demand', 'demand']].describe())

print("\n" + "=" * 60)
print("SAMPLE DISTRIBUTIONS:")
print("=" * 60)
print("\nTime Slot Distribution:")
print(df['time_slot'].value_counts())
print("\nItem Category Distribution:")
print(df['item_category'].value_counts())
print("\nWeather Distribution:")
print(df['weather'].value_counts())
print("\nDay of Week Distribution:")
print(df['day_of_week'].value_counts())

# Save to CSV
filename = "demand_history_dataset.csv"
df.to_csv(filename, index=False)
print(f"\n" + "=" * 60)
print(f"Dataset saved to:{'Dataset-1 Demand History'}")
print("=" * 60)