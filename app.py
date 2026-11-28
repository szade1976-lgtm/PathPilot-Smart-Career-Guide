from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

CAREERS = [
    {
        "name": "Chartered Accountant (CA)",
        "category": "Finance & Accounting",
        "description": "Work with accounts, audits, taxation, financial reporting, and business advice.",
        "subjects": ["accounts", "business", "math"],
        "interests": ["money", "business", "detail"],
        "skills": ["analytical", "detail", "problem solving"],
        "study_path": "CA Foundation, Intermediate, Articleship, Final",
    },
    {
        "name": "ACCA Professional",
        "category": "International Finance",
        "description": "Build an international career in accounting, audit, and finance.",
        "subjects": ["accounts", "business", "economics"],
        "interests": ["money", "business", "international"],
        "skills": ["analytical", "detail", "communication"],
        "study_path": "ACCA qualification, practical experience, relevant degree",
    },
    {
        "name": "Marketing Manager",
        "category": "Marketing",
        "description": "Develop campaigns, understand customers, and grow brands.",
        "subjects": ["business", "english", "economics"],
        "interests": ["creativity", "business", "people"],
        "skills": ["communication", "creative", "leadership"],
        "study_path": "BBA, Marketing degree, internships, MBA optional",
    },
    {
        "name": "Human Resources Manager",
        "category": "Management",
        "description": "Help organizations recruit, develop, and manage their people.",
        "subjects": ["business", "english", "economics"],
        "interests": ["people", "leadership", "business"],
        "skills": ["communication", "leadership", "organization"],
        "study_path": "BBA or degree, HR specialization, internships",
    },
    {
        "name": "Business Analyst",
        "category": "Business & Technology",
        "description": "Analyze business problems and help companies make better decisions.",
        "subjects": ["business", "economics", "math"],
        "interests": ["business", "technology", "problem solving"],
        "skills": ["analytical", "problem solving", "communication"],
        "study_path": "Business or related degree, Excel, data and analysis skills",
    },
    {
        "name": "Entrepreneur",
        "category": "Business",
        "description": "Build, manage, and grow your own business or startup.",
        "subjects": ["business", "economics", "accounts"],
        "interests": ["business", "creativity", "leadership"],
        "skills": ["leadership", "creative", "problem solving"],
        "study_path": "Any relevant degree, business experience, practical projects",
    },
    {
        "name": "Economist",
        "category": "Economics & Policy",
        "description": "Study markets, economic trends, policies, and financial data.",
        "subjects": ["economics", "math", "business"],
        "interests": ["research", "money", "analysis"],
        "skills": ["analytical", "research", "problem solving"],
        "study_path": "BA or BSc Economics, higher studies often beneficial",
    },
    {
        "name": "UI/Graphic Designer",
        "category": "Creative Technology",
        "description": "Design visual experiences, websites, apps, and digital content.",
        "subjects": ["english", "business", "art"],
        "interests": ["creativity", "technology", "design"],
        "skills": ["creative", "detail", "communication"],
        "study_path": "Design degree or portfolio, design tools, practice",
    },
    {
        "name": "Software Developer",
        "category": "Technology",
        "description": "Build software, websites, apps, and digital solutions.",
        "subjects": ["math", "technology", "english"],
        "interests": ["technology", "problem solving", "creativity"],
        "skills": ["analytical", "problem solving", "detail"],
        "study_path": "Computer science degree or equivalent skills and projects",
    },
]

@app.route("/")
def home():
    return render_template("index.html", careers=CAREERS)

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json() or {}

    subjects = data.get("subjects", [])
    interests = data.get("interests", [])
    skills = data.get("skills", [])

    results = []

    for career in CAREERS:
        score = 0

        score += len(set(subjects) & set(career["subjects"])) * 2
        score += len(set(interests) & set(career["interests"])) * 3
        score += len(set(skills) & set(career["skills"]))

        if score > 0:
            results.append({
                **career,
                "score": score
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return jsonify(results[:5])

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
