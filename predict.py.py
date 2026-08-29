import joblib

# Trained model load karo
model = joblib.load("model.pkl")

print("\n🏠 HOUSE PRICE PREDICTOR")
print("------------------------")

# User se house details lena
area = float(input("Enter house area (sq ft): "))
bathrooms = int(input("Enter number of bathrooms: "))
bedrooms = int(input("Enter number of bedrooms: "))
age = int(input("Enter house age (years): "))

# Price predict karna
prediction = model.predict([
    [area, bathrooms, bedrooms, age]
])

print("\n💰 Estimated House Price:")
print(f"₹{prediction[0]:,.2f}")