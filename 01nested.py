#Nested , Multi layer condition for real world use(Admission system)
score = 85
income = 250000
sport_quota = True

if score >= 90:
    print("Admission: Merit")
elif score >= 80:
    if income < 300000 or sport_quota:
        print("Admission: Reserved")
    else:
        print("Admission: Waitlist")
else:
    print("Admission: Rejected")\
    