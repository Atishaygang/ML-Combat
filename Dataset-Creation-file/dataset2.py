import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
N_ROWS = 600
START_DATE = datetime(2024, 1, 1)

# Load Dataset 1 to get actual demand
try:
    df1 = pd.read_csv("demand_history_dataset.csv")
    print("✓ Loaded Dataset 1 for reference")
except:
    print("⚠ Dataset 1 not found, creating standalone dataset")
    df1 = None

# Define categorical options
ITEM_PERISHABILITY = ['perishable', 'non-perishable']

# Food items with their properties (matching Dataset 1)
FOOD_ITEMS_PROPS = {
    # Main courses
    'Butter Chicken': {'category': 'main', 'perishable': True, 'shelf_life': 6, 'prep_time': 45, 'cost': 80},
    'Paneer Tikka': {'category': 'main', 'perishable': True, 'shelf_life': 5, 'prep_time': 35, 'cost': 60},
    'Biryani': {'category': 'main', 'perishable': True, 'shelf_life': 8, 'prep_time': 60, 'cost': 70},
    'Veg Thali': {'category': 'main', 'perishable': True, 'shelf_life': 4, 'prep_time': 40, 'cost': 50},
    'Chicken Curry': {'category': 'main', 'perishable': True, 'shelf_life': 6, 'prep_time': 50, 'cost': 75},
    'Fish Fry': {'category': 'main', 'perishable': True, 'shelf_life': 4, 'prep_time': 30, 'cost': 65},
    'Egg Curry': {'category': 'main', 'perishable': True, 'shelf_life': 5, 'prep_time': 25, 'cost': 35},
    'Dal Makhani': {'category': 'main', 'perishable': True, 'shelf_life': 7, 'prep_time': 40, 'cost': 40},
    'Chole Bhature': {'category': 'main', 'perishable': True, 'shelf_life': 5, 'prep_time': 35, 'cost': 45},
    'Pizza': {'category': 'main', 'perishable': True, 'shelf_life': 6, 'prep_time': 30, 'cost': 85},
    
    # Sides
    'Garlic Naan': {'category': 'sides', 'perishable': True, 'shelf_life': 3, 'prep_time': 15, 'cost': 15},
    'Plain Rice': {'category': 'sides', 'perishable': True, 'shelf_life': 4, 'prep_time': 20, 'cost': 20},
    'Jeera Rice': {'category': 'sides', 'perishable': True, 'shelf_life': 4, 'prep_time': 25, 'cost': 25},
    'Roti': {'category': 'sides', 'perishable': True, 'shelf_life': 2, 'prep_time': 10, 'cost': 5},
    'Salad': {'category': 'sides', 'perishable': True, 'shelf_life': 2, 'prep_time': 10, 'cost': 15},
    'Papad': {'category': 'sides', 'perishable': False, 'shelf_life': 720, 'prep_time': 5, 'cost': 3},
    'Raita': {'category': 'sides', 'perishable': True, 'shelf_life': 3, 'prep_time': 15, 'cost': 10},
    'French Fries': {'category': 'sides', 'perishable': True, 'shelf_life': 3, 'prep_time': 20, 'cost': 25},
    'Soup': {'category': 'sides', 'perishable': True, 'shelf_life': 4, 'prep_time': 30, 'cost': 20},
    'Bread Rolls': {'category': 'sides', 'perishable': True, 'shelf_life': 3, 'prep_time': 20, 'cost': 15},
    
    # Drinks
    'Masala Chai': {'category': 'drinks', 'perishable': True, 'shelf_life': 2, 'prep_time': 10, 'cost': 5},
    'Coffee': {'category': 'drinks', 'perishable': True, 'shelf_life': 3, 'prep_time': 8, 'cost': 7},
    'Lassi': {'category': 'drinks', 'perishable': True, 'shelf_life': 3, 'prep_time': 15, 'cost': 15},
    'Cold Coffee': {'category': 'drinks', 'perishable': True, 'shelf_life': 4, 'prep_time': 12, 'cost': 18},
    'Fresh Lime': {'category': 'drinks', 'perishable': True, 'shelf_life': 3, 'prep_time': 8, 'cost': 8},
    'Buttermilk': {'category': 'drinks', 'perishable': True, 'shelf_life': 4, 'prep_time': 10, 'cost': 6},
    'Soft Drink': {'category': 'drinks', 'perishable': False, 'shelf_life': 8760, 'prep_time': 1, 'cost': 12},
    'Mineral Water': {'category': 'drinks', 'perishable': False, 'shelf_life': 8760, 'prep_time': 1, 'cost': 5},
    'Fruit Juice': {'category': 'drinks', 'perishable': True, 'shelf_life': 3, 'prep_time': 15, 'cost': 20},
    'Milkshake': {'category': 'drinks', 'perishable': True, 'shelf_life': 3, 'prep_time': 15, 'cost': 25}
}

# Popularity scores (based on real-world patterns)
POPULARITY_SCORES = {
    'Butter Chicken': 9.2, 'Paneer Tikka': 8.8, 'Biryani': 9.5, 'Veg Thali': 8.0,
    'Chicken Curry': 8.9, 'Fish Fry': 7.5, 'Egg Curry': 7.8, 'Dal Makhani': 8.2,
    'Chole Bhature': 8.5, 'Pizza': 9.0,
    'Garlic Naan': 8.7, 'Plain Rice': 8.0, 'Jeera Rice': 8.3, 'Roti': 8.5,
    'Salad': 7.0, 'Papad': 7.5, 'Raita': 7.8, 'French Fries': 9.0,
    'Soup': 7.2, 'Bread Rolls': 7.5,
    'Masala Chai': 9.2, 'Coffee': 8.8, 'Lassi': 8.5, 'Cold Coffee': 9.0,
    'Fresh Lime': 7.5, 'Buttermilk': 7.2, 'Soft Drink': 8.5, 'Mineral Water': 8.0,
    'Fruit Juice': 8.2, 'Milkshake': 8.8
}

# Generate dates
dates = [START_DATE + timedelta(days=i) for i in range(N_ROWS // 8)]
data = []
current_date = START_DATE

print("\n" + "=" * 60)
print("GENERATING DATASET 2 - Inventory & Cooking History")
print("=" * 60)

for i in range(N_ROWS):
    # Date progression
    if i % 8 == 0:
        current_date = dates[i // 8]
    
    # Random item selection
    item_name = random.choice(list(FOOD_ITEMS_PROPS.keys()))
    item_props = FOOD_ITEMS_PROPS[item_name]
    
    # Get perishability category
    perishability = 'perishable' if item_props['perishable'] else 'non-perishable'
    
    # Shelf life in hours
    shelf_life_hours = item_props['shelf_life']
    
    # Preparation time (minutes)
    preparation_time = item_props['prep_time']
    
    # Cost per plate
    cost_per_plate = item_props['cost']
    
    # Popularity score (with some randomness)
    base_popularity = POPULARITY_SCORES[item_name]
    popularity_score = round(base_popularity + random.uniform(-0.3, 0.3), 1)
    popularity_score = max(0, min(10, popularity_score))
    
    # Get predicted demand (from Model 1)
    if df1 is not None:
        # Find matching demand from Dataset 1
        matching_demands = df1[
            (df1['date'] == current_date.strftime('%Y-%m-%d')) & 
            (df1['item_name'] == item_name)
        ]
        if len(matching_demands) > 0:
            predicted_demand = int(matching_demands['demand'].mean())
            actual_demand_sold = int(predicted_demand * random.uniform(0.85, 1.15))
        else:
            # Fallback if no match found
            base_demand = 50 if item_props['category'] == 'main' else 30 if item_props['category'] == 'sides' else 40
            predicted_demand = int(base_demand * random.uniform(0.8, 1.2))
            actual_demand_sold = int(predicted_demand * random.uniform(0.85, 1.15))
    else:
        # Generate standalone demand
        base_demand = 50 if item_props['category'] == 'main' else 30 if item_props['category'] == 'sides' else 40
        predicted_demand = int(base_demand * random.uniform(0.8, 1.2))
        actual_demand_sold = int(predicted_demand * random.uniform(0.85, 1.15))
    
    # Determine cooked quantity (kitchen decision logic)
    # Factors: predicted demand, popularity, perishability, day of week
    day_factor = 1.0 if current_date.weekday() < 5 else 1.2  # Higher on weekends
    
    # Overcooking tendency based on factors
    overcook_factor = 1.0
    
    # Popular items tend to be overcooked less (better prediction)
    if popularity_score > 8.5:
        overcook_factor *= 0.95
    elif popularity_score < 7.0:
        overcook_factor *= 1.1
    
    # Perishable items cooked more conservatively
    if perishability == 'perishable':
        overcook_factor *= 0.9
    else:
        overcook_factor *= 1.15  # Non-perishable items often overcooked
    
    # Experience factor (kitchen gets better over time)
    experience_factor = 0.95 + (i / N_ROWS) * 0.1
    
    # Calculate cooked quantity
    cooked_quantity = int(predicted_demand * day_factor * overcook_factor * experience_factor * random.uniform(0.95, 1.05))
    cooked_quantity = max(actual_demand_sold + 1, cooked_quantity)  # Always cook at least 1 more than actual
    
    # Calculate leftover quantity
    leftover_quantity = max(0, cooked_quantity - actual_demand_sold)
    
    # Calculate waste percentage
    waste_percentage = round((leftover_quantity / cooked_quantity) * 100, 2) if cooked_quantity > 0 else 0
    
    # Create row
    row = {
        'date': current_date,
        'item_name': item_name,
        'item_category': item_props['category'],
        'item_perishability': perishability,
        'shelf_life_hours': shelf_life_hours,
        'preparation_time': preparation_time,
        'cost_per_plate': cost_per_plate,
        'popularity_score': popularity_score,
        'predicted_demand': predicted_demand,
        'cooked_quantity': cooked_quantity,
        'actual_demand_sold': actual_demand_sold,
        'leftover_quantity': leftover_quantity,
        'waste_percentage': waste_percentage
    }
    
    data.append(row)

# Create DataFrame
df2 = pd.DataFrame(data)

# Reorder columns as per specification
columns_order = [
    'date', 'item_name', 'item_category', 'item_perishability', 
    'shelf_life_hours', 'preparation_time', 'cost_per_plate', 
    'popularity_score', 'predicted_demand', 'cooked_quantity', 
    'actual_demand_sold', 'leftover_quantity', 'waste_percentage'
]
df2 = df2[columns_order]

# Display dataset info
print(f"\nDataset created successfully!")
print(f"Total Rows: {len(df2)}")
print(f"Date Range: {df2['date'].min().date()} to {df2['date'].max().date()}")
print(f"Unique Days: {df2['date'].nunique()}")
print(f"Unique Items: {df2['item_name'].nunique()}")

print("\n" + "=" * 60)
print("DATASET PREVIEW:")
print("=" * 60)
print(df2.head(10))

print("\n" + "=" * 60)
print("COLUMN DESCRIPTIONS:")
print("=" * 60)
for col in df2.columns:
    print(f"• {col}: {df2[col].dtype}")

print("\n" + "=" * 60)
print("STATISTICAL SUMMARY:")
print("=" * 60)
numeric_cols = ['shelf_life_hours', 'preparation_time', 'cost_per_plate', 
                'popularity_score', 'predicted_demand', 'cooked_quantity', 
                'actual_demand_sold', 'leftover_quantity', 'waste_percentage']
print(df2[numeric_cols].describe())

print("\n" + "=" * 60)
print("WASTE ANALYSIS:")
print("=" * 60)
print(f"Average Waste Percentage: {df2['waste_percentage'].mean():.2f}%")
print(f"Total Items Cooked: {df2['cooked_quantity'].sum()}")
print(f"Total Items Sold: {df2['actual_demand_sold'].sum()}")
print(f"Total Leftover: {df2['leftover_quantity'].sum()}")
print(f"Overall Waste Rate: {(df2['leftover_quantity'].sum() / df2['cooked_quantity'].sum() * 100):.2f}%")

print("\n" + "=" * 60)
print("DISTRIBUTION BY CATEGORY:")
print("=" * 60)
category_stats = df2.groupby('item_category').agg({
    'waste_percentage': 'mean',
    'leftover_quantity': 'mean',
    'popularity_score': 'mean',
    'cooked_quantity': 'sum'
}).round(2)
print(category_stats)

print("\n" + "=" * 60)
print("PERISHABILITY IMPACT:")
print("=" * 60)
perish_stats = df2.groupby('item_perishability').agg({
    'waste_percentage': 'mean',
    'shelf_life_hours': 'mean',
    'leftover_quantity': 'mean'
}).round(2)
print(perish_stats)

# Save to CSV
filename = "inventory_cooking_dataset.csv"
df2.to_csv(filename, index=False)
print(f"\n" + "=" * 60)
print(f"Dataset saved to: {filename}")
print("=" * 60)

# Create correlation analysis
print("\n" + "=" * 60)
print("CORRELATION WITH WASTE PERCENTAGE:")
print("=" * 60)
correlations = df2[numeric_cols].corr()['waste_percentage'].sort_values(ascending=False)
for feature, corr in correlations.items():
    if feature != 'waste_percentage':
        print(f"{feature:25s}: {corr:+.3f}")