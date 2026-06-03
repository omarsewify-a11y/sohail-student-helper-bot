print("================================")
print("   Sohail Student Helper Bot")
print("================================")

while True:

    question = input("\nAsk a question (type 'exit' to quit): ").lower()

    if question == "exit":
        print("Thank you for using Sohail Student Helper Bot.")
        break

    elif "internship" in question:
        print("\nCategory: Internship")
        print("Please contact your internship coordinator for schedules and requirements.")

    elif "course" in question or "subject" in question:
        print("\nCategory: Course Information")
        print("Please check your course portal for course materials and updates.")

    elif "schedule" in question or "class" in question:
        print("\nCategory: Schedule")
        print("Please refer to the latest schedule shared by your instructor.")

    elif "technical" in question or "support" in question:
        print("\nCategory: Technical Support")
        print("Please contact the technical support team for assistance.")

    else:
        print("\nCategory: Unknown")
        print("Sorry, I do not understand that question yet.")
