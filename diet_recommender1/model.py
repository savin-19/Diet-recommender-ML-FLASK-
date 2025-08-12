import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder

def train_model():
    df = pd.read_csv('data/diet_data.csv')
    df.dropna(inplace=True)

    le_goal = LabelEncoder()
    df['goal_encoded'] = le_goal.fit_transform(df['goal'])

    le_diet = LabelEncoder()
    df['diet_encoded'] = le_diet.fit_transform(df['diet_plan'])

    X = df[['age', 'bmi']]
    y = df['diet_encoded']

    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(X, y)

    # Map predicted labels back to diet_plan
    diet_map = dict(zip(y, df['diet_plan']))
    return model, diet_map

def predict_goal(model, diet_map, age, bmi, goal):
    prediction = model.predict([[age, bmi]])[0]
    return diet_map.get(prediction, "No matching plan found.")
