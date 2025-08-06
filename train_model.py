import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Step 1: Load dataset
data_path = "data/creditcard.csv"
df = pd.read_csv(data_path)

print("Dataset shape:", df.shape)
print(df.head())

# Step 2: Feature Engineering
# Scale both Amount and Time together
scaler = StandardScaler()
df[['scaled_amount', 'scaled_time']] = scaler.fit_transform(df[['Amount', 'Time']])

# Drop original Amount and Time
df = df.drop(['Amount', 'Time'], axis=1)

# Step 3: Split into features (X) and labels (y)
X = df.drop('Class', axis=1)
y = df['Class']

# Step 4: Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training set shape:", X_train.shape)
print("Test set shape:", X_test.shape)

# Step 5: Model Training - RandomForestClassifier
rf_model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
rf_model.fit(X_train, y_train)

# Step 6: Model Evaluation
y_pred = rf_model.predict(X_test)
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Step 7: Save the trained model and scaler
joblib.dump(rf_model, "fraud_model.pkl")
print("Model saved as fraud_model.pkl")

joblib.dump(scaler, "scaler.pkl")
print("Scaler saved as scaler.pkl")