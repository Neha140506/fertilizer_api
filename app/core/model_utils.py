import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer

def train_fertilizer_model():
    data = {
        'soil_type': ['Alluvial','Alluvial','Alluvial','Alluvial',
                      'Black','Black','Black','Black',
                      'Red','Red','Red','Red',
                      'Laterite','Laterite','Laterite','Laterite',
                      'Desert','Desert','Desert','Desert',
                      'Alluvial','Black','Red','Laterite'],
        'crop_type': ['Rice','Rice','Rice','Rice',
                      'Wheat','Wheat','Wheat','Wheat',
                      'Maize','Maize','Maize','Maize',
                      'Pulses','Pulses','Pulses','Pulses',
                      'Cotton','Cotton','Cotton','Cotton',
                      'Sugarcane','Millets','Vegetables','Vegetables'],
        'growth_stage': ['Seedling','Vegetative','Flowering','Maturity',
                         'Seedling','Vegetative','Flowering','Maturity',
                         'Seedling','Vegetative','Flowering','Maturity',
                         'Seedling','Vegetative','Flowering','Maturity',
                         'Seedling','Vegetative','Flowering','Maturity',
                         'Vegetative','Flowering','Seedling','Maturity'],
        'avg_temp': [27,30,33,29,22,25,28,24,26,29,32,28,24,27,30,25,31,34,36,32,28,30,26,29],
        'avg_humidity': [85,80,75,78,60,65,70,62,70,68,72,65,60,65,68,63,55,50,45,52,75,78,80,70],
        'recommendation_id': [0,1,2,6,3,4,5,6,1,2,5,6,4,1,2,6,5,2,1,6,3,5,0,6]
    }

    df = pd.DataFrame(data)
    X = df[['soil_type','crop_type','growth_stage','avg_temp','avg_humidity']]
    y = df['recommendation_id']

    categorical_features = ['soil_type','crop_type','growth_stage']
    preprocessor = make_column_transformer(
        (OneHotEncoder(handle_unknown='ignore'), categorical_features),
        remainder='passthrough'
    )

    X_processed = preprocessor.fit_transform(X)
    model = RandomForestClassifier(random_state=42)
    model.fit(X_processed, y)
    return model, preprocessor
