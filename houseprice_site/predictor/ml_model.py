import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeRegressor

# Train model once
np.random.seed(42)

rows = 300
Area = np.random.randint(600, 2500, rows)
Bedrooms = np.random.randint(1, 6, rows)
Bathrooms = np.random.randint(1, 4, rows)
Age = np.random.randint(0, 30, rows)

Price = (
    Area * 3000 +
    Bedrooms * 500000 +
    Bathrooms * 300000 -
    Age * 80000
)

Price = np.maximum(Price, 1500000)

df = pd.DataFrame({
    'Area': Area,
    'Bedrooms': Bedrooms,
    'Bathrooms': Bathrooms,
    'Age': Age,
    'Price': Price
})

X = df[['Area', 'Bedrooms', 'Bathrooms', 'Age']]
y = df['Price']

model = DecisionTreeRegressor(max_depth=6, random_state=1)
model.fit(X, y)

def predict_price(area, bedrooms, bathrooms, age):
    data = pd.DataFrame(
        [[area, bedrooms, bathrooms, age]],
        columns=['Area', 'Bedrooms', 'Bathrooms', 'Age']
    )
    return int(model.predict(data)[0])
