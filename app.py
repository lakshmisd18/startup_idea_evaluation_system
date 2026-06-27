from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        idea = request.form["idea"]
        market = request.form["market"]
        investment = int(request.form["investment"])

        score = 0

        if investment > 500000:
            score += 30
        else:
            score += 15

        if market.lower() in ["technology", "healthcare", "education", "ai"]:
            score += 40
        else:
            score += 20

        if len(idea) > 20:
            score += 30
        else:
            score += 15

        if score >= 80:
            market_potential = "High"
            risk = "Low"
            recommendation = "Highly Recommended"

        elif score >= 60:
            market_potential = "Medium"
            risk = "Moderate"
            recommendation = "Recommended"

        else:
            market_potential = "Low"
            risk = "High"
            recommendation = "Not Recommended"

        # Business Plan Summary
        business_plan = f"""
Startup Idea: {idea}

Target Market: {market}

Investment: ₹{investment}

Recommended Strategy:
Launch MVP first and validate market demand before scaling.
"""

        swot = {
            "Strengths": "Innovative business concept",
            "Weaknesses": "Limited resources",
            "Opportunities": "Growing market demand",
            "Threats": "Strong competition"
        }

        result = {
            "score": score,
            "market_potential": market_potential,
            "risk": risk,
            "recommendation": recommendation,
            "swot": swot,
            "business_plan": business_plan
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)