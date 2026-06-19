import joblib

model = joblib.load("scam_model.pkl")

message = input("Enter Message: ")

prediction = model.predict([message])

if prediction[0] == 1:
    print("SCAM CALL / FRAUD ALERT")
else:
    print("SAFE CALL")