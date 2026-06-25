def main():
    # Step 1: Data Specifications
    room_numbers = {
        "CSC101": "3004",
        "CSC102": "4501",
        "CSC103": "6755",
        "NET110": "1244",
        "COM241": "1411"
    }

    instructors = {
        "CSC101": "Haynes",
        "CSC102": "Alvarado",
        "CSC103": "Rich",
        "NET110": "Burke",
        "COM241": "Lee"
    }

    meeting_times = {
        "CSC101": "8:00 a.m.",
        "CSC102": "9:00 a.m.",
        "CSC103": "10:00 a.m.",
        "NET110": "11:00 a.m.",
        "COM241": "1:00 p.m."
    }

    # Step 2: Program Logic
    course_input = input("Enter a course number (e.g., CSC101): ").strip().upper()

    if course_input in room_numbers:
        print(f"\nCourse Details for {course_input}:")
        print(f"Room Number:   {room_numbers[course_input]}")
        print(f"Instructor:    {instructors[course_input]}")
        print(f"Meeting Time:  {meeting_times[course_input]}")
    else:
        print(f"\nError: Course '{course_input}' not found in the system.")

if __name__ == "__main__":
    main()