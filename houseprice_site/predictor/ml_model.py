import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeRegressor

def predict_price(area, bedrooms, bathrooms, age):
    data = {
        'Area': [800, 1000, 1200, 1500, 1800],
        'Bedrooms': [2, 2, 3, 3, 4],
        'Bathrooms': [1, 2, 2, 3, 3],
        'Age': [15, 10, 8, 5, 2],
        'Price': [3000000, 4000000, 5000000, 6500000, 8000000]
    }

    df = pd.DataFrame(data)

    # Features and target
    X = df[['Area', 'Bedrooms', 'Bathrooms', 'Age']]
    y = df['Price']

    # Decision Tree model
    model = DecisionTreeRegressor(max_depth=4, random_state=1)
    model.fit(X, y)

    # New house data (use DataFrame to avoid warnings)
    new_house = pd.DataFrame(
        [[area, bedrooms, bathrooms, age]],
        columns=['Area', 'Bedrooms', 'Bathrooms', 'Age']
    )

    return int(model.predict(new_house)[0])
