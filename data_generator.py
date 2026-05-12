import random
import pandas as pd

ISSUE_GROUPS = {
    "Workload": ["Q1", "Q2", "Q3", "Q4", "Q5"],
    "Emotional": ["Q6", "Q7", "Q8", "Q9"],
    "Motivation": ["Q10", "Q11", "Q12", "Q13"],
    "WorkLife": ["Q14", "Q15", "Q16", "Q17"],
    "Team": ["Q18", "Q19", "Q20", "Q21"],
    "Leadership": ["Q22", "Q23", "Q24", "Q25"],
    "Growth": ["Q26", "Q27", "Q28", "Q29"],
    "Control": ["Q30", "Q31", "Q32"],
    "Culture": ["Q33", "Q34", "Q35", "Q36"],
    "Harassment": ["Q37", "Q38", "Q39", "Q40"],
    "Ethics": ["Q41", "Q42", "Q43"],
    "Security": ["Q44", "Q45", "Q46"],
    "Physical": ["Q47", "Q48", "Q49"],
    "Retention": ["Q50", "Q51", "Q52"]
}


def base_employee():
    """Start with a mostly healthy employee"""
    return {f"Q{i}": random.choice([1, 2]) for i in range(1, 53)}


def apply_issue_stress(row, questions, severity):
    """
    Increase stress for a specific issue
    severity: 'medium' or 'high'
    """
    for q in questions:
        if severity == "medium":
            row[q] = random.choice([2, 3])
        elif severity == "high":
            row[q] = random.choice([3, 4])


def generate_employee_profile():
    row = base_employee()

    # Decide overall burnout level
    burnout_type = random.choices(
        ["Low", "Medium", "High"],
        weights=[0.4, 0.35, 0.25]
    )[0]

    if burnout_type == "Low":
        # Mostly healthy, maybe 1 mild issue
        issue = random.choice(list(ISSUE_GROUPS.values()))
        apply_issue_stress(row, issue, "medium")

    elif burnout_type == "Medium":
        # 2–3 medium stress issues
        issues = random.sample(list(ISSUE_GROUPS.values()), 2)
        for issue in issues:
            apply_issue_stress(row, issue, "medium")

    else:  # High burnout
        # 1–2 severe issues + retention impact
        issues = random.sample(list(ISSUE_GROUPS.values()), 2)
        for issue in issues:
            apply_issue_stress(row, issue, "high")

        apply_issue_stress(row, ISSUE_GROUPS["Retention"], "high")

    row["label"] = burnout_type
    return row


def generate_dataset(samples=1000):
    data = [generate_employee_profile() for _ in range(samples)]
    return pd.DataFrame(data)
