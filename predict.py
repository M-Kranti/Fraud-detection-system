import pandas as pd
import joblib

# Step 1: Load the trained model and scaler
model = joblib.load("fraud_model.pkl")
scaler = joblib.load("scaler.pkl")

# Step 2: Load new data
new_data_path = "data/new_data.csv"  # Ensure this file exists
df_new = pd.read_csv(new_data_path)
print("New data loaded:")
print(df_new)

# Step 3: Apply same scaling as training
df_new[['scaled_amount', 'scaled_time']] = scaler.transform(df_new[['Amount', 'Time']])

# Drop original Amount and Time
df_new = df_new.drop(['Amount', 'Time'], axis=1)

# Step 4: Predict
predictions = model.predict(df_new)

# Step 5: Output results
df_new['Prediction'] = predictions
df_new['Prediction_Label'] = df_new['Prediction'].map({0: 'Not Fraud', 1: 'Fraud'})

print("\nPrediction Results:")
print(df_new[['Prediction', 'Prediction_Label']])

# Save predictions to CSV
df_new.to_csv("predictions.csv", index=False)
print("\nPredictions saved to predictions.csv")