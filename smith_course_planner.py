# Project: Smith Course & Schedule Planner
# Authors: Rouan Chen and Frida Li
# Course: CSC110
# Date: November 28, 2026
# Version: Prototype I
# Description: A program that helps students organize their courses
# and manage their weekly schedules.


def main():
    """Displays the main menu and handles user choices."""
    courses = []
    # Store all courses in a list.
    print("Welcome to Smith Course & Schedule Planner!")
    
    while True:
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
            print("Invalid choice. Please enter a number again.")

def add_course(courses):
    """Adds a new course to the course list."""
    course_code = input("Enter the course code (e.g. CSC110): ")
    credit = int(input("Enter the number of credits: "))
    days = input("Enter meeting days (e.g. Mon Wed Fri): ").split()
    start_time = input("Enter start time (HH:MM): ")
    end_time = input("Enter end time (HH:MM): ")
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
    
    print("Your courses:")

    for course in courses:
        course_code = course[0]
        credit = course[1]
        days = course[2]
        start_time = course[3]
        end_time = course[4]
        location = course[5]

        print(f"Course: {course_code}")
        print(f"Credits: {credit}")
        print(f"Days: {' '.join(days)}")
        print(f"Time: {start_time} - {end_time}")
        print(f"Location: {location}")
        print()
        

def remove_course(courses):
    """Removes a selected course from the course list."""

    # Display all courses.
    # Ask the user which course to remove.
    # Remove the selected course from the list.

    print("This feature is still in progress.")
    
    
def calculate_credits(courses):
    """Calculates the total number of credits."""

    # Go through each course.
    # Add up the credits.
    # Display the total credits.

    print("This feature is still in progress.")
    

def display_schedule(courses):
    """Displays the weekly course schedule."""

    # Go through each weekday.
    # Find the courses on that day.
    # Display the courses and their meeting times.

    print("This feature is still in progress.")
    

def check_conflicts(courses):
    """Checks for time conflicts between courses."""

    # Compare each pair of courses.
    # Check if they meet on the same day.
    # Check if their meeting times overlap.
    # Display any time conflicts.

    print("This feature is still in progress.")
    
        
main()
