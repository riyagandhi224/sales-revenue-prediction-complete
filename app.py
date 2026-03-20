from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load model
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        tv = float(request.form['tv'])
        radio = float(request.form['radio'])
        newspaper = float(request.form['newspaper'])

        # Prediction
        prediction = model.predict([[tv, radio, newspaper]])
        sales = round(prediction[0], 2)

        # Calculations
        total = tv + radio + newspaper
        profit = sales - total

        return render_template('index.html',
                               prediction_text=f"📊 Estimated Sales: ₹ {sales} lakhs",
                               profit_text=f"💸 Estimated Profit: ₹ {round(profit,2)} lakhs",
                               total_text=f"💰 Total Investment: ₹ {round(total,2)} lakhs")

    except:
        return render_template('index.html',
                               prediction_text="⚠️ Please enter valid numbers!",
                               profit_text="",
                               total_text="")

if __name__ == "__main__":
    app.run(debug=True)