
import pandas as pd
import joblib

model = joblib.load("earthquick.pkl")

print("\n================================")
print("      EARTHQUAKE ALERT SYSTEM")
print("================================")

features = {}

features["magnitude"] = float(input("Enter magnitude: "))
features["depth"] = float(input("Enter depth: "))
features["sig"] = float(input("Enter earthquake significance score.(sig): "))
features["mmi"] = float(input("Enter Modified Mercalli Intensity. (MMI): "))
features["cdi"] = float(input("Enter Community Decimal Intensity. (CDI): "))
new_data = pd.DataFrame([features])

prediction = model.predict(new_data)[0]
probability = model.predict_proba(new_data)[0]


print("\n================================")
print("<------EARTHQUAKE PREDICTION------>")
print("================================")

print("Predicted Alert:", prediction.upper())

if prediction == "green":
    print("\nAlert Level: LOW")
    print("\nPotential Risk:")
    print("- Low alert classification")
    print("- No significant risk indicated by this category")

elif prediction == "yellow":
    print("\nAlert Level: MODERATE")
    print("\nPotential Risk:")
    print("- Moderate shaking concern")
    print("- Possible minor damage")
    print("- Stay informed about local alerts")

elif prediction == "orange":
    print("\nAlert Level: HIGH")
    print("\nPotential Risk:")
    print("- Strong ground shaking possible")
    print("- Possible structural damage")
    print("- Infrastructure may be affected")

elif prediction == "red":
    print("\nAlert Level: SEVERE")
    print("\nPotential Risk:")
    print("- Severe ground shaking")
    print("- Possible building damage")
    print("- Infrastructure damage")
    print("- Potential injuries")

else:
    print("\nUnknown alert category")

print("\n================================")
