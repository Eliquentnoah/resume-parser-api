
from flask import Flask, request, jsonify
import re

app = Flask(__name__)

def estimate_experience(text):
    matches = re.findall(r'(\d{4})\s*[–\-]\s*(\d{4}|Present)', text)
    total_years = 0
    for start, end in matches:
        end_year = 2025 if end == 'Present' else int(end)
        total_years += end_year - int(start)
    return total_years

@app.route('/parse_resume', methods=['POST'])
def parse_resume():
    data = request.get_json()
    resume_text = data.get('resume_text', '')

    name_match = re.search(r'Resume of ([A-Z][a-zA-Z]*)', resume_text)
    name = name_match.group(1) if name_match else "Unknown"

    skills_match = re.search(r'Skills:\s*(.*?)
', resume_text, re.DOTALL)
    skills = [s.strip() for s in skills_match.group(1).split(',')] if skills_match else []

    software_match = re.search(r'Software:\s*(.*?)
', resume_text, re.DOTALL)
    software = [s.strip() for s in software_match.group(1).split(',')] if software_match else []

    systems_match = re.search(r'Systems:\s*(.*?)
', resume_text, re.DOTALL)
    systems = [s.strip() for s in systems_match.group(1).split(',')] if systems_match else []

    total_experience = estimate_experience(resume_text)
    skill_experience = {skill: round(total_experience / len(skills), 2) if skills else 0 for skill in skills}

    return jsonify({
        "name": name,
        "skills": skill_experience,
        "software": software,
        "systems": systems
    })

if __name__ == '__main__':
    app.run(debug=True)
