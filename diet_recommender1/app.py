from flask import Flask, render_template, request, send_file
from model import train_model, predict_goal
from utils import generate_diet_pdf

app = Flask(__name__)
model, diet_map = train_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    age = int(request.form['age'])
    bmi = float(request.form['bmi'])
    goal = request.form['goal']

    prediction = predict_goal(model, diet_map, age, bmi, goal)

    # Generate PDF
    user_info = {'age': age, 'bmi': bmi, 'goal': goal}
    pdf_path = generate_diet_pdf(user_info, prediction)

    return render_template('index.html', prediction=prediction, show_pdf=True)

@app.route('/download')
def download():
    return send_file("diet_plan.pdf", as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
