import kfp
from kfp.components import create_component_from_func

# 1. Data Extraction Component
def load_data(url: str, output_csv: kfp.components.OutputPath(str)):
    import pandas as pd
    df = pd.read_csv(url)
    df.to_csv(output_csv, index=False)

# 2. Preprocessing Component
def preprocess_data(input_csv: kfp.components.InputPath(str), 
                    train_csv: kfp.components.OutputPath(str),
                    test_csv: kfp.components.OutputPath(str)):
    import pandas as pd
    from sklearn.model_selection import train_test_split
    
    df = pd.read_csv(input_csv)
    # Simple cleaning: drop missing values
    df.dropna(inplace=True)
    
    train, test = train_test_split(df, test_size=0.2, random_state=42)
    train.to_csv(train_csv, index=False)
    test.to_csv(test_csv, index=False)

# 3. Model Training Component
def train_model(train_csv: kfp.components.InputPath(str),
                model_pkl: kfp.components.OutputPath(str)):
    import pandas as pd
    import pickle
    from sklearn.ensemble import RandomForestRegressor
    
    df = pd.read_csv(train_csv)
    X = df.drop(columns=['medv']) # Assuming Boston dataset target is 'medv'
    y = df['medv']
    
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X, y)
    
    with open(model_pkl, 'wb') as f:
        pickle.dump(model, f)

# 4. Evaluation Component
def evaluate_model(test_csv: kfp.components.InputPath(str),
                   model_pkl: kfp.components.InputPath(str),
                   metrics_file: kfp.components.OutputPath(str)):
    import pandas as pd
    import pickle
    from sklearn.metrics import r2_score
    
    df = pd.read_csv(test_csv)
    X = df.drop(columns=['medv'])
    y = df['medv']
    
    with open(model_pkl, 'rb') as f:
        model = pickle.load(f)
        
    y_pred = model.predict(X)
    score = r2_score(y, y_pred)
    
    with open(metrics_file, 'w') as f:
        f.write(f"R2 Score: {score}")
    print(f"Model R2 Score: {score}")

# COMPILATION TO YAML
# This block generates the YAML files in the components/ folder
if __name__ == "__main__":
    create_component_from_func(
        load_data, 
        output_component_file='components/load_data.yaml',
        base_image='python:3.9',
        packages_to_install=['pandas']
    )
    create_component_from_func(
        preprocess_data, 
        output_component_file='components/preprocess_data.yaml',
        base_image='python:3.9',
        packages_to_install=['pandas', 'scikit-learn']
    )
    create_component_from_func(
        train_model, 
        output_component_file='components/train_model.yaml',
        base_image='python:3.9',
        packages_to_install=['pandas', 'scikit-learn']
    )
    create_component_from_func(
        evaluate_model, 
        output_component_file='components/evaluate_model.yaml',
        base_image='python:3.9',
        packages_to_install=['pandas', 'scikit-learn']
    )