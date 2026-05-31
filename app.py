from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///patients.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Patient Table
class Patient(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(100))

    dob = db.Column(db.String(20))

    email = db.Column(db.String(100))

    glucose = db.Column(db.Float)

    haemoglobin = db.Column(db.Float)

    cholesterol = db.Column(db.Float)

    remarks = db.Column(db.String(200))

# Create Database
with app.app_context():
    db.create_all()

# Home Page




@app.route("/")
def home():

    patients = Patient.query.all()
    total_patients = len(patients)

    return render_template(
        "index.html",
        patients=patients,
        total_patients=total_patients
    )
    return output

    for p in patients:
        output += f"""
        Name: {p.full_name}<br>
        Email: {p.email}<br>
        Glucose: {p.glucose}<br><br>
        """

    return output

# Add Patient
@app.route("/add", methods=["GET", "POST"])
def add_patient():

    if request.method == "POST":

        full_name = request.form["full_name"]
        dob = request.form["dob"]
        email = request.form["email"]

        glucose = float(request.form["glucose"])
        haemoglobin = float(request.form["haemoglobin"])
        cholesterol = float(request.form["cholesterol"])

        remarks = "Healthy"

        if glucose > 140:
            remarks = "High Diabetes Risk"

        elif cholesterol > 240:
            remarks = "High Cholesterol Risk"

        elif haemoglobin < 12:
            remarks = "Possible Anaemia"

        patient = Patient(
            full_name=full_name,
            dob=dob,
            email=email,
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            remarks=remarks
        )
        

        db.session.add(patient)
        db.session.commit()

    return redirect("/")

    return render_template("add_patient.html")
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_patient(id):

    patient = Patient.query.get_or_404(id)

    if request.method == "POST":

        patient.full_name = request.form["full_name"]
        patient.email = request.form["email"]
        patient.glucose = float(request.form["glucose"])
        patient.haemoglobin=float(request.form["haemoglobin"])
        patient.cholesterol=float(request.form["cholesterol"])

        db.session.commit()

        return redirect("/")

    return render_template(
        "edit_patient.html",
        patient=patient
    )
@app.route("/delete/<int:id>")
def delete_patient(id):

    patient = Patient.query.get_or_404(id)

    db.session.delete(patient)

    db.session.commit()

    return redirect("/")

 

# Run Application
if __name__ == "__main__":
    app.run(debug=True)