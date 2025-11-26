import streamlit as st
import json

rules_json = """
[
 {
 "name": "Top merit candidate",
 "priority": 100,
 "conditions": [
 ["cgpa", ">=", 3.7],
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
 "name": "Good candidate - partial scholarship",
 "priority": 80,
 "conditions": [
 ["cgpa", ">=", 3.3],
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
 "name": "Need-based review",
 "priority": 70,
 "conditions": [
 ["cgpa", ">=", 2.5],
 ["family_income", "<=", 4000]
 ],
 "action": {
 "decision": "REVIEW",
 "reason": "High need but borderline academic score"
 }
 },
 {
 "name": "Low CGPA – not eligible",
 "priority": 95,
 "conditions": [
 ["cgpa", "<", 2.5]
 ],
 "action": {
 "decision": "REJECT",
 "reason": "CGPA below minimum scholarship requirement"
 }
 },
 {
 "name": "Serious disciplinary record",
 "priority": 90,
 "conditions": [
 ["disciplinary_actions", ">=", 2]
 ],
 "action": {
 "decision": "REJECT",
 "reason": "Too many disciplinary records"
 }
 }
]
"""

rules = json.loads(rules_json)

def evaluate_condition(applicant, field, operator, value):
    actual = applicant[field]
    
    if operator == ">=":
        return actual >= value
    if operator == "<=":
        return actual <= value
    if operator == ">":
        return actual > value
    if operator == "<":
        return actual < value
    if operator == "==":
        return actual == value
    return False


def evaluate_rules(applicant_data, rules):
    matched_rules = []

    for rule in rules:
        conditions_met = True
        
        for condition in rule["conditions"]:
            field, operator, value = condition
            if not evaluate_condition(applicant_data, field, operator, value):
                conditions_met = False
                break

        if conditions_met:
            matched_rules.append(rule)

    if matched_rules:
        matched_rules.sort(key=lambda r: r["priority"], reverse=True)
        selected = matched_rules[0]
        return selected

    return None

st.title("🎓 Scholarship Advisory System (Rule-Based)")
st.write("Enter applicant details to determine scholarship eligibility.")

cgpa = st.number_input("CGPA", min_value=0.00, max_value=4.00, step=0.01)
co_curricular = st.number_input("Co-curricular Score (0-100)", min_value=0, max_value=100, step=1)
family_income = st.number_input("Family Income (RM)", min_value=0, step=100)
disciplinary = st.number_input("Disciplinary Actions", min_value=0, step=1)

if st.button("Evaluate Scholarship"):
    applicant = {
        "cgpa": cgpa,
        "co_curricular_score": co_curricular,
        "family_income": family_income,
        "disciplinary_actions": disciplinary
    }

    result_rule = evaluate_rules(applicant, rules)

    st.subheader("📄 Evaluation Result")

    if result_rule:
        st.success(f"Decision: {result_rule['action']['decision']}")
        st.write(f"Reason: {result_rule['action']['reason']}")
        st.write(f"Rule Applied: {result_rule['name']}")
    else:
        st.error("No matching rule found.")
