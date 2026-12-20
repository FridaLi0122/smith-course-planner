# Smith Course & Schedule Planner

## Team Members

Rouan Chen and Frida Li

## About Our Project

We created a course planner to help Smith students organize their courses and weekly schedules. Students can enter their course information and use the menu to manage their courses, calculate total credits, view their weekly schedules, and check for time conflicts.

## Files

- `smith_course_planner.py`: Our main Python program.
- `README.md`: Information about our project and how to use it.
- `WorkDiary.md`: A record of our work and progress throughout the project.

## How to Run the Program

Open `smith_course_planner.py` in Thonny and click Run. No additional packages or files are needed.

The program will show a menu with seven options:

1. Add a course
2. Remove a course
3. View my courses
4. Calculate total credits
5. View weekly schedule
6. Check time conflicts
7. Exit

Enter a number to choose what you want to do and follow the instructions. After each task, the program will return to the main menu.

When adding a course, enter the course code, credits, meeting days, start time, end time, and location. Use three-letter abbreviations for meeting days, such as Mon Wed Fri, and use the 24-hour time format, such as 10:50 or 14:30.

Enter 7 to exit the program.

## Prototype I

For our first prototype, we finished the main menu and the functions for adding and viewing courses. Users could add multiple courses and view their course codes, credits, meeting days, times, and locations.

We also tested the menu to make sure users could choose different options and return to the main menu.

## Prototype II

For our second prototype, we completed the remaining core functions for removing courses, calculating total credits, displaying the weekly schedule, and checking for time conflicts. We also added input validation to prevent invalid credit inputs from crashing the program.

## Final Version

For our final version, we fixed bugs and made several improvements to the program:

- Fixed issues with meeting days in the course list, weekly schedule, and conflict detection.
- Added input validation for course codes, meeting days, and times.
- Prevented users from adding duplicate courses.
- Made sure the end time is later than the start time.
- Sorted courses by their starting times in the weekly schedule.
- Tested all seven menu options and different edge cases.

## Testing

We tested the program with multiple courses, overlapping schedules, invalid inputs, duplicate course codes, and empty course lists. We also checked whether the total credits and weekly schedule updated correctly after removing a course.

## Current Limitations

The program stores course information while it is running. Course information is not saved after the program is closed.
