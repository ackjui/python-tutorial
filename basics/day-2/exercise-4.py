marks = [45, 82, 67, 91, 38]
scores = marks
for post, score in enumerate(scores, start=1):
    if score >= 90:
        grade = "A"
    elif score >= 70:
        grade = "B"
    else:
        grade = "C"
    
    print(f"{post} {score} {grade}")

