from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    calculation = ""

    if request.method == "POST":
        calculation = request.form.get("calculation", "")
        try:
            if calculation == "interest":
                principal = float(request.form.get("principal", 0))
                rate = float(request.form.get("rate", 0))
                time = float(request.form.get("time", 0))
                if min(principal, rate, time) < 0:
                    raise ValueError("Values cannot be negative.")
                result = (principal * rate * time) / 100
                result = f"₹{result:,.2f}"
                explanation = "Simple Interest = (Principal × Rate × Time) ÷ 100"

            elif calculation == "circle":
                radius = float(request.form.get("radius", 0))
                if radius < 0:
                    raise ValueError("Radius cannot be negative.")
                result = math.pi * radius ** 2
                result = f"{result:,.2f} square units"
                explanation = "Area = π × radius²"

            elif calculation == "percentage":
                obtained = float(request.form.get("obtained", 0))
                total = float(request.form.get("total", 0))
                if obtained < 0 or total < 0:
                    raise ValueError("Values cannot be negative.")
                if total == 0:
                    raise ValueError("Total value must be greater than zero.")
                result = (obtained / total) * 100
                result = f"{result:,.2f}%"
                explanation = "Percentage = (Obtained ÷ Total) × 100"
            else:
                raise ValueError("Please choose a calculation.")

            return render_template("index.html", result=result, explanation=explanation,
                                   calculation=calculation, error=None)
        except ValueError as exc:
            error = str(exc) if str(exc) else "Please enter valid numbers."
        except (TypeError, OverflowError):
            error = "Please enter valid numbers."

    return render_template("index.html", result=result, explanation="", calculation=calculation, error=error)

if __name__ == "__main__":
    app.run(debug=True)
