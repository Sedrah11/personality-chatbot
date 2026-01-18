import streamlit as st
import pandas as pd

# ============================
# QUESTIONS
# ============================
questions = [
    "What’s your favorite color and why does it speak to you?",
    "Do you feel more guided by emotions or logic in daily life?",
    "When facing challenges, do you push through or step back?",
    "How do you usually recharge your energy?",
    "What experience shaped your personality the most?",
    "Do you prefer planning ahead or going with the flow?",
    "How do you express anger or sadness?",
    "What is one thing you would like to improve about yourself?",
    "Do you value freedom or stability more?",
    "What motivates you more: achieving goals or enjoying the process?"
]

# ============================
# SESSION STATE
# ============================
if "step" not in st.session_state:
    st.session_state.step = 0

if "answers" not in st.session_state:
    st.session_state.answers = {}

# ============================
# COLOR PROFILE (QUALITATIVE)
# ============================
def color_profile(color):
    profiles = {
        "blue": {
            "traits": ["calm", "thoughtful"],
            "hobbies": ["reading", "swimming"],
            "jobs": ["psychologist", "teacher"],
            "character": "Elsa (Frozen)"
        },
        "red": {
            "traits": ["energetic", "confident"],
            "hobbies": ["sports", "public speaking"],
            "jobs": ["entrepreneur", "athlete"],
            "character": "Iron Man"
        },
        "green": {
            "traits": ["grounded", "practical"],
            "hobbies": ["hiking", "gardening"],
            "jobs": ["engineer", "environmentalist"],
            "character": "Samwise Gamgee"
        },
        "yellow": {
            "traits": ["optimistic", "creative"],
            "hobbies": ["drawing", "brainstorming ideas"],
            "jobs": ["designer", "marketer"],
            "character": "Joy (Inside Out)"
        },
        "black": {
            "traits": ["mysterious", "strong-willed"],
            "hobbies": ["writing", "night walks"],
            "jobs": ["detective", "strategist"],
            "character": "Batman"
        },
        "white": {
            "traits": ["peaceful", "honest"],
            "hobbies": ["meditation", "journaling"],
            "jobs": ["counselor", "philosopher"],
            "character": "Aang (Avatar)"
        },
        "purple": {
            "traits": ["imaginative", "visionary"],
            "hobbies": ["art", "storytelling"],
            "jobs": ["artist", "innovator"],
            "character": "Doctor Strange"
        }
    }
    return profiles.get(color)

# ============================
# PERSONALITY ENGINE (BIG FIVE)
# ============================
def analyze_personality(answers):
    profile = {
        "Openness": 5,
        "Conscientiousness": 5,
        "Extraversion": 5,   # low = introverted
        "Agreeableness": 5,
        "Emotional Stability": 5,
    }

    def intensity(text):
        strong_words = ["very", "always", "deeply", "strongly", "extremely", "a lot"]
        return 2 if any(w in text for w in strong_words) else 1

    detected_color = None

    for q, ans in answers.items():
        text = ans.lower()
        w = intensity(text)

        # Q0 – Color
        if q == "0":
            for c in ["blue", "red", "green", "yellow", "black", "white", "purple"]:
                if c in text:
                    detected_color = c
                    break

            if "blue" in text or "white" in text:
                profile["Emotional Stability"] += w
            if "red" in text:
                profile["Extraversion"] += w
            if "green" in text or "black" in text:
                profile["Conscientiousness"] += w
            if "yellow" in text or "purple" in text:
                profile["Openness"] += w
            if "black" in text:
                profile["Extraversion"] -= 1

        # Q1 – Emotion vs logic
        if q == "1":
            if "emotion" in text:
                profile["Agreeableness"] += w
                profile["Conscientiousness"] -= w
            if "logic" in text:
                profile["Conscientiousness"] += w
                profile["Agreeableness"] -= w

        # Q2 – Challenges
        if q == "2":
            if any(x in text for x in ["push", "persist", "face"]):
                profile["Conscientiousness"] += w
                profile["Emotional Stability"] += 1
            if any(x in text for x in ["step back", "avoid"]):
                profile["Emotional Stability"] -= 1

        # Q3 – Energy source (correct introversion logic)
        if q == "3":
            social = any(x in text for x in ["people", "friends", "social"])
            solo = any(x in text for x in ["alone", "quiet", "solitude"])

            if social and not solo:
                profile["Extraversion"] += w
            elif solo and not social:
                profile["Extraversion"] -= w

        # Q4 – Life experience
        if q == "4":
            if "growth" in text or "learned" in text:
                profile["Openness"] += w
            if "loss" in text or "trauma" in text:
                profile["Emotional Stability"] -= w

        # Q5 – Planning vs flow
        if q == "5":
            if "plan" in text:
                profile["Conscientiousness"] += w
            if "flow" in text:
                profile["Openness"] += w
                profile["Conscientiousness"] -= 1

        # Q6 – Emotional expression
        if q == "6":
            if "talk" in text or "share" in text:
                profile["Agreeableness"] += w
            if "hide" in text or "internalize" in text:
                profile["Emotional Stability"] -= w

        # Q7 – Self improvement
        if q == "7":
            profile["Openness"] += 1

        # Q8 – Freedom vs stability
        if q == "8":
            if "freedom" in text:
                profile["Openness"] += w
            if "stability" in text:
                profile["Emotional Stability"] += w

        # Q9 – Motivation
        if q == "9":
            if "achieve" in text or "goal" in text:
                profile["Conscientiousness"] += w
            if "process" in text or "journey" in text or "enjoy" in text:
                profile["Openness"] += w

    for t in profile:
        profile[t] = max(0, min(10, profile[t]))

    return profile, detected_color

# ============================
# ARCHETYPE
# ============================
def archetype(profile):
    dominant = max(profile, key=profile.get)
    return {
        "Openness": "🎨 The Creator",
        "Conscientiousness": "🎯 The Achiever",
        "Extraversion": "🌍 The Explorer",
        "Agreeableness": "💙 The Caregiver",
        "Emotional Stability": "🧘 The Anchor"
    }[dominant]

# ============================
# MOVIE MATCH + WHY
# ============================
def movie_match(profile):
    dominant = max(profile, key=profile.get)

    if dominant == "Conscientiousness":
        return "Hermione Granger", "You are disciplined and goal-driven.", "Hermione reflects your structure and dedication."
    if dominant == "Openness":
        return "Luna Lovegood", "You are imaginative and open-minded.", "Luna mirrors your creative worldview."
    if dominant == "Extraversion":
        return "Tony Stark (Iron Man)", "You gain energy from expression and ideas.", "Iron Man reflects your confidence and creativity."
    if dominant == "Agreeableness":
        return "Samwise Gamgee", "You lead with empathy and loyalty.", "Samwise reflects emotional strength and care."
    return "Captain America", "You remain calm and grounded.", "Captain America reflects emotional balance and values."

# ============================
# PERSONALITY SUMMARY
# ============================
def personality_summary(profile):
    O, C, E, A, S = profile.values()

    return (
        "Your personality reflects a balance between how you explore ideas, pursue goals, connect with others, "
        "and regulate emotions. "
        f"You show {'strong curiosity and creativity' if O >= 7 else 'a grounded mindset' if O <= 3 else 'a healthy balance between curiosity and practicality'}. "
        f"You are {'highly goal-oriented' if C >= 7 else 'flexible and spontaneous' if C <= 3 else 'adaptable and organized'}. "
        f"Socially, you {'gain energy from people' if E >= 7 else 'recharge best through solitude' if E <= 3 else 'balance social time with personal space'}. "
        f"Emotionally, you {'are deeply empathetic' if A >= 7 else 'value independence' if A <= 3 else 'balance empathy with boundaries'}. "
        f"Under stress, you {'remain calm' if S >= 7 else 'feel emotions intensely' if S <= 3 else 'recover with time'}."
    )

# ============================
# UI
# ============================
st.title("🧠 Deep Personality Reflection")
st.caption("Answer honestly — your responses shape a unique profile.")

st.progress(st.session_state.step / len(questions))

if st.session_state.step < len(questions):
    q = questions[st.session_state.step]
    st.markdown(f"### {q}")

    answer = st.text_area(
        "Your answer:",
        key=f"q{st.session_state.step}",
        placeholder="Write freely…"
    )

    if st.button("Next ➡️") and answer.strip():
        st.session_state.answers[str(st.session_state.step)] = answer
        st.session_state.step += 1
        st.rerun()

else:
    profile, detected_color = analyze_personality(st.session_state.answers)
    arch = archetype(profile)
    character, reason, why = movie_match(profile)

    st.subheader("📊 Personality Profile")
    df = pd.DataFrame(profile.items(), columns=["Trait", "Score"]).set_index("Trait")
    st.bar_chart(df)

    st.subheader("📝 Personality Summary")
    st.info(personality_summary(profile))

    st.subheader("🧩 Archetype")
    st.success(arch)

    st.subheader("🎬 Main Character Match")
    st.write(f"**{character}**")
    st.write(reason)
    st.info(why)

    if detected_color:
        color_data = color_profile(detected_color)
        if color_data:
            st.subheader("🎨 Color Personality Influence")
            st.write(f"**Traits:** {', '.join(color_data['traits'])}")
            st.write(f"**Hobbies:** {', '.join(color_data['hobbies'])}")
            st.write(f"**Career paths:** {', '.join(color_data['jobs'])}")
            st.write(f"**Color Character Match:** {color_data['character']}")

    if st.button("🔄 Restart"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.rerun()
