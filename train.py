import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import joblib

# 1. Data load karo
data = pd.read_csv("data.csv")

# 2. Features select karo
X = data[["area", "bathrooms", "bedrooms", "age"]]

# 3. Target select karo
y = data["price"]

# 4. Data ko training aur testing mein divide karo
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Machine Learning model banao
model = LinearRegression()

# 6. Model ko train karo
model.fit(X_train, y_train)

# 7. Test data se prediction karo
predictions = model.predict(X_test)

# 8. Model ki error check karo
error = mean_absolute_error(y_test, predictions)

print("✅ Model trained successfully!")
print(f"Average prediction error: ₹{error:,.2f}")

# 9. Trained model save karo
joblib.dump(model, "model.pkl")

print("✅ Model saved as model.pkl")