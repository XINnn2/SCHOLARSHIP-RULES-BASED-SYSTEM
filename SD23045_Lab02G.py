import streamlit as st

rules = [
{
"name": "Top merit candidate", "priority": 100,
"conditions": [ ["cgpa", ">=", 3.7],
["co_curricular_score", ">=", 80],
["family_income", "<=", 8000],
["disciplinary_actions", "==", 0]
],
"action": {
"decision": "AWARD_FULL",
"reason": "Excellent academic & co-curricular performance, with acceptable need"
}
},
{
"name": "Good candidate - partial scholarship", "priority": 80,
"conditions": [ ["cgpa", ">=", 3.3],
["co_curricular_score", ">=", 60],
["family_income", "<=", 12000],
["disciplinary_actions", "<=", 1]
],
"action": {
"decision": "AWARD_PARTIAL",
"reason": "Good academic & involvement record with moderate need"
}
},
{
"name": "Need-based review", "priority": 70, "conditions": [
["cgpa", ">=", 2.5],
["family_income", "<=", 4000]
],
"action": { "decision": "REVIEW",
"reason": "High need but borderline academic score"
}
},
{
"name": "Low CGPA – not eligible", "priority": 95,
"conditions": [ ["cgpa", "<", 2.5]
],
"action": { "decision": "REJECT",
"reason": "CGPA below minimum scholarship requirement"
 
}
},
{
"name": "Serious disciplinary record", "priority": 90,
"conditions": [ ["disciplinary_actions", ">=", 2]
],
"action": { "decision": "REJECT",
"reason": "Too many disciplinary records"
}
}
]

def evaluate_rules(applicant, rules):
    matched_rules = []

    for rule in rules:
        passed = True
        for cond in rule["conditions"]:
            field, op, value = cond
            applicant_value = applicant.get(field, None)

            if op == ">=" and not (applicant_value >= value): passed = False
            if op == "<=" and not (applicant_value <= value): passed = False
            if op == ">"  and not (applicant_value > value):  passed = False
            if op == "<"  and not (applicant_value < value):  passed = False
            if op == "==" and not (applicant_value == value): passed = False
            if op == "!=" and not (applicant_value != value): passed = False

        if passed:
            matched_rules.append(rule)

    if not matched_rules:
        return {"decision": "NO_RULE_MATCH", "reason": "Applicant does not meet any rule criteria."}

    # Pick rule with highest priority
    best_rule = sorted(matched_rules, key=lambda r: r["priority"], reverse=True)[0]
    return best_rule["action"]

st.title("🎓 Scholarship Advisory Rule-Based System")
st.write("This tool helps the university evaluate applicants using a transparent rule-based framework.")

st.subheader("📌 Applicant Information")

cgpa = st.number_input("Cumulative GPA (CGPA)", min_value=0.0, max_value=4.0, step=0.01)
income = st.number_input("Monthly Family Income (RM)", min_value=0, step=50)
co_score = st.slider("Co-curricular Involvement Score", 0, 100)
service_hours = st.number_input("Community Service Hours", min_value=0, step=1)
semester = st.number_input("Current Semester", min_value=1, max_value=12, step=1)
discip = st.number_input("Number of Disciplinary Actions", min_value=0, step=1)

applicant = {
    "cgpa": cgpa,
    "family_income": income,
    "co_curricular_score": co_score,
    "community_service_hours": service_hours,
    "current_semester": semester,
    "disciplinary_actions": discip
}

# Button to process evaluation
if st.button("Evaluate Scholarship Eligibility"):
    result = evaluate_rules(applicant, rules)

    st.subheader("🎯 Decision Result")
    st.success(f"**Decision:** {result['decision']}")
    st.info(f"**Reason:** {result['reason']}")

