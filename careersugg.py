# -------------------------------------------------------
# Career Suggestion App (Conditional Statements Only)
# -------------------------------------------------------

print("\n--- Career Suggestion App ---\n")

# Input Section
strongest_subject = input("Enter your strongest subject (math/science/computer/commerce/arts): ").strip().lower()
interest_in_coding = int(input("Rate your interest in coding (0–10): "))
likes_math = input("Do you enjoy mathematics? (yes/no): ").strip().lower()
creativity_level = int(input("Rate your creativity (0–10): "))
communication_level = int(input("Rate your communication skills (0–10): "))

print("\n--- Suggested Career Path ---")

# Decision-Making Logic
if interest_in_coding >= 8 and strongest_subject in ["math", "computer", "science"]:
    print("Recommended: AI / Machine Learning Engineer")
    print("Reason: High coding passion + strong analytical background.")

elif interest_in_coding >= 6 and creativity_level >= 7:
    print("Recommended: Full-Stack Web Developer / UI-UX Engineer")
    print("Reason: Good coding interest + strong creativity.")

elif likes_math == "yes" and strongest_subject in ["math", "economics", "commerce"]:
    print("Recommended: Data Analyst / Business Analyst")
    print("Reason: Math-oriented thinking + analytical subjects.")

elif communication_level >= 7:
    print("Recommended: Product Manager / Tech Consultant")
    print("Reason: Strong communication skills suitable for leadership roles.")

elif creativity_level >= 8:
    print("Recommended: Graphic Designer / UI Designer")
    print("Reason: Very high creativity score.")

else:
    print("Recommended: General IT roles (QA, Support Engineer, SysAdmin)")
    print("Reason: Balanced skill profile across all areas.")

print("\n---------------------------------------")