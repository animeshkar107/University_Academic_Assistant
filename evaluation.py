
from generation import generate_answer

questions = [
    # Academic Regulations
    "What is the minimum attendance requirement?",
    "How many semesters are there in an academic year?",
    "What is the internal assessment weightage?",
    "What is the end-semester examination weightage?",
    "What is the minimum overall passing percentage?",
    "What grade is awarded for 90 to 100 marks?",
    "How many weeks does each semester normally last?",
    "What is the minimum end-semester examination passing percentage?",
    "What is the grade for marks between 80 and 89?",
    "What happens when a student scores below 40 marks?",
    "What happens if a student has less than 75% attendance?",
    "What is the supplementary examination policy?",
    "What is the policy regarding academic integrity?",
    "How can a student apply for leave?",

    # CSE Syllabus
    "How many years is the B.Tech CSE programme?",
    "Which subjects are taught in the first year?",
    "Which subjects are taught in the second year?",
    "Which subjects are taught in the third year?",
    "What subjects are included in the fourth year?",
    "Which subjects are related to database management?",
    "Is Artificial Intelligence included in the CSE syllabus?",
    "Is an internship included in the fourth year?",

    # Admission Guidelines
    "What documents are required for admission?",
    "How is student selection conducted?",
    "Is Mathematics required for B.Tech CSE admission?",
    "Which documents are required for admission verification?",
    "How are admission applications evaluated?",

    # Unanswerable Questions
    "What is the hostel fee?",
    "What is the exact admission deadline?",
    "What is the university's official address?"
]


for i, question in enumerate(questions, start=1):

    print("\n" + "=" * 60)
    print(f"QUESTION {i}: {question}")

    try:
        answer = generate_answer(question)

        print("\nAI ANSWER:")
        print(answer)

    except Exception as error:
        print("\nERROR:", error)


print("\n" + "=" * 60)
print("EVALUATION COMPLETED")
print("Total questions tested:", len(questions))
