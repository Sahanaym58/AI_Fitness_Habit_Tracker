from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Motivational Messages
motivations = [
    "💪 One workout today is better than none!",
    "🔥 Stay consistent. Success comes from discipline.",
    "🏆 Your body can achieve what your mind believes.",
    "❤️ Health is the greatest wealth.",
    "🚀 Small progress is still progress."
]

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    # User Inputs
    name = request.form['name']
    age = int(request.form['age'])
    height = float(request.form['height'])
    weight = float(request.form['weight'])
    goal = request.form['goal']
    mood = request.form['mood']
    sleep = int(request.form['sleep'])
    water = int(request.form['water'])
    workouts = int(request.form['workouts'])
    skipped = int(request.form['skipped'])

    # BMI Calculation
    h = height / 100
    bmi = round(weight / (h * h), 2)

    if bmi < 18.5:
        bmi_status = "Underweight"
    elif bmi < 25:
        bmi_status = "Normal"
    elif bmi < 30:
        bmi_status = "Overweight"
    else:
        bmi_status = "Obese"

    # Behavioural AI Habit Score
    score = 100

    score -= skipped * 10

    if sleep < 7:
        score -= 15

    if water < 3:
        score -= 10

    if workouts < 4:
        score -= 20

    if mood == "Tired":
        score -= 15

    if score < 0:
        score = 0

    # AI Prediction
    if score >= 80:
        prediction = "Excellent Habit"
        risk = "Low"
        workout_plan = "🏋️ Full Body Workout"

    elif score >= 60:
        prediction = "Good Habit"
        risk = "Medium"
        workout_plan = "🏃 Cardio + Strength"

    elif score >= 40:
        prediction = "Need Improvement"
        risk = "High"
        workout_plan = "🚶 Walking + Yoga"

    else:
        prediction = "High Risk of Skipping Workout"
        risk = "Very High"
        workout_plan = "🧘 Meditation + Light Walk"

    # Dynamic Schedule
    if skipped >= 3:
        schedule = [
            "Monday - Walking",
            "Wednesday - Yoga",
            "Friday - Cardio"
        ]
    else:
        schedule = [
            "Monday - Gym",
            "Tuesday - Cardio",
            "Wednesday - Strength",
            "Thursday - Yoga",
            "Friday - HIIT"
        ]

    # Water Reminder
    if water < 3:
        reminder = "💧 Drink at least 3L water today."
    else:
        reminder = "✅ Excellent hydration."

    # Sleep Analysis
    if sleep < 7:
        sleep_msg = "😴 Improve your sleep schedule."
    else:
        sleep_msg = "🌙 Great sleep quality."

    # Goal Recommendation
    if goal == "Weight Loss":
        recommendation = "30 min Cardio + Healthy Diet"

    elif goal == "Muscle Gain":
        recommendation = "Strength Training + High Protein"

    else:
        recommendation = "Yoga + Jogging"

    calories = workouts * 250

    message = random.choice(motivations)

    return render_template(
        "result.html",
        name=name,
        age=age,
        goal=goal,
        bmi=bmi,
        bmi_status=bmi_status,
        score=score,
        prediction=prediction,
        risk=risk,
        workout_plan=workout_plan,
        recommendation=recommendation,
        reminder=reminder,
        sleep_msg=sleep_msg,
        calories=calories,
        schedule=schedule,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)