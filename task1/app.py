import streamlit as st

# ---------------------------
# Intelligent AI Reasoning Engine
# ---------------------------
def ai_reasoning(stage, goal, challenge):
    stage = stage.lower()
    goal = goal.lower()
    challenge = challenge.lower()

    # Program Decision Logic
    if ("student" in stage or "fresher" in stage) and "job" in goal:
        if "confidence" in challenge or "clarity" in challenge:
            program = "Iron Lady Career Confidence Bootcamp"
            reason = "focuses on mindset building, mentorship, and career clarity for beginners"
        elif "skills" in challenge or "technical" in challenge:
            program = "Iron Lady Tech Foundation Program"
            reason = "builds strong technical fundamentals required for entry-level IT roles"
        else:
            program = "Iron Lady Career Launch Program"
            reason = "offers end-to-end guidance from learning to placement"
        journey = "Awareness → Exploration → Enrollment"

    elif "working" in stage and ("switch" in goal or "upskill" in goal):
        if "time" in challenge:
            program = "Iron Lady Flexible Upskilling Program"
            reason = "supports learning alongside work with flexible schedules"
        else:
            program = "Iron Lady Career Transition Program"
            reason = "helps professionals move into new roles with structured mentoring"
        journey = "Consideration → Skill Upgrade → Career Transition"

    elif "break" in stage:
        program = "Iron Lady Restart Her Career Program"
        reason = "supports women restarting careers with confidence and updated skills"
        journey = "Re-engagement → Learning → Workforce Re-entry"

    else:
        program = "Iron Lady Mentorship Program"
        reason = "provides personalized career guidance and direction"
        journey = "Engagement → Mentorship → Growth"

    # Focus Area Detection
    if "confidence" in challenge:
        focus = "confidence building"
    elif "skills" in challenge or "technical" in challenge:
        focus = "technical skill development"
    elif "job" in challenge or "placement" in challenge:
        focus = "job readiness & placement"
    elif "time" in challenge:
        focus = "time management & flexibility"
    else:
        focus = "overall career clarity"

    return program, reason, focus, journey


# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="Iron Lady AI Assistant", layout="centered")

st.title("🤖 Iron Lady AI Career Guidance Assistant")
st.caption("Smart career guidance designed for women, powered by AI reasoning.")

career_stage = st.selectbox(
    "Your current career stage",
    ["Student", "Fresher", "Working Professional", "Career Break"]
)

career_goal = st.selectbox(
    "Your primary career goal",
    ["Get first IT job", "Upskill", "Switch career", "Return to workforce"]
)

challenge = st.text_area(
    "Describe your biggest career challenge",
    placeholder="Example: I lack technical skills and confidence to attend interviews"
)

if st.button("Generate AI Recommendation"):
    if challenge.strip() == "":
        st.warning("Please describe your challenge so the AI can reason properly.")
    else:
        program, reason, focus, journey = ai_reasoning(
            career_stage,
            career_goal,
            challenge
        )

        st.success("✨ AI Recommendation Generated")

        st.markdown(f"""
### 🎯 Recommended Iron Lady Program
**{program}**

### 🧠 Why this program?
Based on your career stage (**{career_stage}**) and your challenge related to **{focus}**,  
this program was recommended because it **{reason}**.

### 🧭 Customer Journey Stage
**{journey}**

### ✅ Suggested Next Action
Enroll in the program or connect with an Iron Lady career mentor for personalized guidance.
""")
