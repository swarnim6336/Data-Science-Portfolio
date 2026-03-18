import pandas as pd
import numpy as np
import os

def generate_ames_housing_data(output_path, n_records=1460): # Standard Ames size
    np.random.seed(42)
    
    # Neighborhoods with different base prices
    neighborhoods = {
        'NorthAmes': 140000, 'CollegeCreek': 190000, 'OldTown': 110000, 
        'Edwards': 120000, 'Somerset': 230000, 'Gilbert': 180000, 
        'NridgHt': 310000, 'Sawyer': 130000, 'Northridg': 330000
    }
    
    data = []
    neigh_list = list(neighborhoods.keys())
    
    for i in range(n_records):
        neigh = np.random.choice(neigh_list)
        base_price = neighborhoods[neigh]
        
        # Features
        gr_liv_area = np.random.normal(1500, 500)
        gr_liv_area = max(500, gr_liv_area) # Min 500 sqft
        
        year_built = np.random.randint(1950, 2024)
        total_rooms = int(gr_liv_area / 200) + np.random.randint(-1, 2)
        total_rooms = max(3, total_rooms)
        
        full_bath = np.random.choice([1, 2, 3], p=[0.4, 0.5, 0.1])
        overall_qual = np.random.randint(3, 11) # 1-10 scale
        
        # Target: SalePrice (influenced by features + noise)
        sale_price = (base_price * 0.4) + \
                     (gr_liv_area * 80) + \
                     ((year_built - 1950) * 500) + \
                     (overall_qual * 15000) + \
                     np.random.normal(0, 15000)
        
        data.append([
            i+1, neigh, int(gr_liv_area), year_built, total_rooms, 
            full_bath, overall_qual, int(sale_price)
        ])
        
    df = pd.DataFrame(data, columns=[
        'Id', 'Neighborhood', 'GrLivArea', 'YearBuilt', 'TotRmsAbvGrd', 
        'FullBath', 'OverallQual', 'SalePrice'
    ])
    
    df.to_csv(output_path, index=False)
    print(f"✅ Ames-style Housing dataset generated: {output_path} ({n_records} records)")

if __name__ == "__main__":
    os.makedirs(r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_03_HousingPrices\data', exist_ok=True)
    generate_ames_housing_data(r'C:\Users\eyesi\.gemini\antigravity\scratch\Portfolio\Project_03_HousingPrices\data\house_prices.csv')
