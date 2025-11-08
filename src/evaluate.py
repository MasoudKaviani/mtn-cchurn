import pandas as pd
import pickle
import json
import yaml
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load parameters
with open('params.yaml', 'r') as f:
    params = yaml.safe_load(f)

# Load test data
test_df = pd.read_csv('data/processed/test.csv')
X_test = test_df.drop('custcat', axis=1)
y_test = test_df['custcat']

# Load model
with open('models/model.pkl', 'rb') as f:
    model = pickle.load(f)

# Make predictions
y_pred = model.predict(X_test)

# Calculate metrics
metrics = {
    'accuracy': float(accuracy_score(y_test, y_pred)),
    'precision': float(precision_score(y_test, y_pred, average='weighted')),
    'recall': float(recall_score(y_test, y_pred, average='weighted')),
    'f1_score': float(f1_score(y_test, y_pred, average='weighted'))
}

# Save metrics
with open('metrics.json', 'w') as f:
    json.dump(metrics, f, indent=2)

print("✓ Model evaluated:")
for metric, value in metrics.items():
    print(f"  {metric}: {value:.4f}")