# Project: Smith Course & Schedule Planner
# Authors: Rouan Chen and Frida Li
# Course: CSC110
# Date: December 20, 2026
# Version: Final Project
# Description: A program that helps Smith students manage their
# courses, calculate total credits, view weekly schedules,
# and check for time conflicts.


def main():
    """Displays the main menu and handles user choices."""
    courses = []
    print("Welcome to Smith Course & Schedule Planner!")
    
    while True:
        print("=== Main Menu ===")
        print("1. Add a course")
        print("2. Remove a course")
        print("3. View my courses")
        print("4. Calculate total credits")
        print("5. View weekly schedule")
        print("6. Check time conflicts")
        print("7. Exit")
        
        choice = input("Choose an option (1-7): ")
        
        if choice == "1":
            add_course(courses)
        elif choice == "2":
            remove_course(courses)
        elif choice == "3":
            view_courses(courses)
        elif choice == "4":
            calculate_credits(courses)
        elif choice == "5":
            display_schedule(courses)
        elif choice == "6":
            check_conflicts(courses)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


def add_course(courses):
    """Adds a new course to the course list with input validation."""
        # Prevent empty or duplicate course codes.
    while True:
        course_code = input("Enter the course code (e.g. CSC110): ").strip().upper()

        if course_code == "":
            print("Course code cannot be empty.")
        elif any(course[0] == course_code for course in courses):
            print("This course has already been added.")
        else:
            break
    
    # Input validation for credits so non-integers don't crash the program
    while True:
        try:
            credit = int(input("Enter the number of credits: "))
            if credit > 0:
                break
            print("Credits must be a positive number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid whole number for credits.")
            
    valid_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    while True:
        days = input("Enter meeting days (e.g. Mon Wed Fri): ").title().split()

        if days and all(day in valid_days for day in days):
            break

        print("Invalid days. Please use Mon, Tue, Wed, Thu, Fri, Sat, or Sun.")
        # Validate the time range before adding a course.
    while True:
        start_time = input("Enter start time (HH:MM): ")
        end_time = input("Enter end time (HH:MM): ")

        start = time_to_minutes(start_time)
        end = time_to_minutes(end_time)

        if start == -1 or end == -1:
            print("Invalid time. Please use HH:MM format.")
        elif end <= start:
            print("End time must be later than start time.")
        else:
            break
    location = input("Enter location: ")
    
    # Store all information for one course in a list.
    course = [course_code, credit, days, start_time, end_time, location]
    courses.append(course)
    print(f"{course_code} has been added successfully!")
    
    
def view_courses(courses):
    """Displays all courses added by the user."""
    if len(courses) == 0:
        print("No courses have been added yet.")
        return
    
    print("--- Your Courses ---")
    for i, course in enumerate(courses, 1):
        course_code = course[0]
        credit = course[1]
        days = course[2]
        start_time = course[3]
        end_time = course[4]
        location = course[5]

        print(f"{i}. Course: {course_code}")
        print(f"Credits: {credit}")
        print(f"Days: {' '.join(days)}")
        print(f"Time: {start_time} - {end_time}")
        print(f"Location: {location}")
        print()
        

def remove_course(courses):
    """Removes a selected course from the course list by course code."""
    if len(courses) == 0:
        print("No courses have been added yet.")
        return
    
    view_courses(courses)
    course_code = input("Enter the course code you want to remove (e.g. CSC110): ")
    
    found = False
    for course in courses[:]:
        if course[0].upper() == course_code.upper():
            courses.remove(course)
            found = True
            print(f"Course {course_code} has been removed successfully.")
            
    if not found:
        print(f" No course with code '{course_code}' was found.")
    
    
def calculate_credits(courses):
    """Calculates and displays the total number of credits."""
    if len(courses) == 0:
        print("No courses have been added yet. Total credits: 0")
        return
    
    total = 0
    for course in courses:
        total += course[1]
        
    print(f"Total credits across all courses: {total}")
    

def display_schedule(courses):
    """Displays the weekly course schedule ordered by weekdays."""
    if len(courses) == 0:
        print("No courses have been added yet.")
        return
    
    weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    print("==============================")
    print("      YOUR WEEKLY SCHEDULE    ")
    print("==============================")
    
    for day in weekdays:
        day_courses = []

        for course in courses:
            # Check if the day matches case-insensitively
            if any(d.lower() == day.lower() for d in course[2]):
                day_courses.append(course)

        if day_courses:
            # Sort courses by their starting times.
            day_courses.sort(key=lambda c: time_to_minutes(c[3]))

            print(f"{day}:")
            for c in day_courses:
                print(f"- {c[0]}: {c[3]} - {c[4]} @ {c[5]}")

    print("==============================")
    

def time_to_minutes(time_str):
    """Converts a valid time string to minutes from midnight."""
    try:
        parts = time_str.split(":")
        if len(parts) == 2:
            hours = int(parts[0])
            minutes = int(parts[1])

            if 0 <= hours <= 23 and 0 <= minutes <= 59:
                return hours * 60 + minutes

    except ValueError:
        pass

    return -1


def check_conflicts(courses):
    """Checks for time conflicts between any pair of courses."""
    if len(courses) < 2:
        print("You need at least 2 courses to check for time conflicts.")
        return
    
    conflicts_found = False
    print("--- Checking for Time Conflicts ---")
    
    for i in range(len(courses)):
        for j in range(i + 1, len(courses)):
            c1 = courses[i]
            c2 = courses[j]
            
            # Find common meeting days between course 1 and course 2
            common_days = [d for d in c1[2] if any(d.lower() == other.lower() for other in c2[2])]
            
            if common_days:
                start1 = time_to_minutes(c1[3])
                end1 = time_to_minutes(c1[4])
                start2 = time_to_minutes(c2[3])
                end2 = time_to_minutes(c2[4])
                
                # Check if time intervals overlap: start1 < end2 and start2 < end1
                if start1 < end2 and start2 < end1:
                    conflicts_found = True
                    print(f"CONFLICT DETECTED between {c1[0]} and {c2[0]} on: {', '.join(common_days)}")
                    print(f"- {c1[0]}: {c1[3]} - {c1[4]}")
                    print(f"- {c2[0]}: {c2[3]} - {c2[4]}")
                    
    if not conflicts_found:
        print("No time conflicts found! Your schedule looks good.")
    print("-" * 35)
    
        
main()