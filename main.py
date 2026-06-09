# Day 13: Submission & Review System
# Simple Python program for managing student reports and reviews

import datetime
import os

def show_menu():
    """Display the main menu options"""
    print("\n" + "="*50)
    print("  DAY 13 - SUBMISSION & REVIEW SYSTEM")
    print("="*50)
    print("1. Submit Report")
    print("2. View All Reports") 
    print("3. Add Peer Review")
    print("4. View All Reviews")
    print("5. Add Improvement Goal")
    print("6. View Improvement Goals")
    print("7. Class Dashboard")
    print("8. Exit")
    print("-"*50)

def get_timestamp():
    """Get current timestamp in readable format"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

def get_next_report_number():
    """Find the next report number by counting existing reports"""
    if not os.path.exists("reports.txt"):
        return 1
    
    with open("reports.txt", "r") as file:
        lines = file.readlines()
        return len(lines) + 1

def submit_report():
    """Feature F1: Submit Report"""
    print("\n--- SUBMIT REPORT ---")
    
    # Get all required information
    name = input("Enter your name: ")
    scope = input("Enter target scope: ")
    tools = input("Enter tools used: ")
    finding = input("Enter key finding: ")
    impact = input("Enter impact summary: ")
    
    # Create report entry
    report_num = get_next_report_number()
    timestamp = get_timestamp()
    
    report_line = f"[REPORT #{report_num}] | {timestamp} | Student: {name} | Scope: {scope} | Tools: {tools} | Finding: {finding} | Impact: {impact}\n"
    
    # Save to file
    with open("reports.txt", "a") as file:
        file.write(report_line)
    
    print(f"\nReport #{report_num} submitted successfully!")

def view_all_reports():
    """Feature F2: View All Reports"""
    print("\n--- ALL REPORTS ---")
    
    if not os.path.exists("reports.txt"):
        print("No reports found.")
        return
    
    with open("reports.txt", "r") as file:
        reports = file.readlines()
    
    if not reports:
        print("No reports found.")
        return
    
    for i, report in enumerate(reports, 1):
        parts = report.strip().split(" | ")
        if len(parts) >= 6:
            print(f"\n{parts[0]}")  # Report number and timestamp
            print(f"Time: {parts[1]}")
            print(f"{parts[2]}")     # Student name
            print(f"{parts[3]}")     # Scope
            print(f"{parts[4]}")     # Tools
            print(f"{parts[5]}")     # Finding
            print(f"{parts[6]}")     # Impact
            print("-" * 40)

def add_peer_review():
    """Feature F3: Add Peer Review"""
    print("\n--- ADD PEER REVIEW ---")
    
    # First show available reports
    if not os.path.exists("reports.txt"):
        print("No reports available to review.")
        return
    
    with open("reports.txt", "r") as file:
        reports = file.readlines()
    
    if not reports:
        print("No reports available to review.")
        return
    
    print("Available reports:")
    for i, report in enumerate(reports, 1):
        parts = report.strip().split(" | ")
        if len(parts) >= 3:
            print(f"Report #{i}: {parts[2]}")  # Show report number and student name
    
    # Get review details
    try:
        report_num = int(input("\nEnter report number to review: "))
        if report_num < 1 or report_num > len(reports):
            print("Invalid report number!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return
    
    reviewer = input("Enter your name (reviewer): ")
    well_done = input("What was done well: ")
    improve = input("What needs improvement: ")
    
    try:
        score = int(input("Score (1-10): "))
        if score < 1 or score > 10:
            print("Score must be between 1 and 10!")
            return
    except ValueError:
        print("Please enter a valid score!")
        return
    
    # Create review entry
    timestamp = get_timestamp()
    review_line = f"[REVIEW] | {timestamp} | For Report #{report_num} | Reviewer: {reviewer} | Well done: {well_done} | Improve: {improve} | Score: {score}/10\n"
    
    # Save to file
    with open("reviews.txt", "a") as file:
        file.write(review_line)
    
    print(f"\nReview for Report #{report_num} submitted successfully!")

def view_all_reviews():
    """Feature F4: View All Reviews"""
    print("\n--- ALL REVIEWS ---")
    
    if not os.path.exists("reviews.txt"):
        print("No reviews found.")
        return
    
    with open("reviews.txt", "r") as file:
        reviews = file.readlines()
    
    if not reviews:
        print("No reviews found.")
        return
    
    for review in reviews:
        parts = review.strip().split(" | ")
        if len(parts) >= 7:
            print(f"\n{parts[0]}")  # Review header
            print(f"Time: {parts[1]}")
            print(f"{parts[2]}")     # For Report #X
            print(f"{parts[3]}")     # Reviewer name
            print(f"{parts[4]}")     # Well done
            print(f"{parts[5]}")     # Improve
            print(f"{parts[6]}")     # Score
            print("-" * 40)

def add_improvement_goal():
    """Feature F5: Add Improvement Goal"""
    print("\n--- ADD IMPROVEMENT GOAL ---")
    
    name = input("Enter your name: ")
    goal = input("Enter your improvement goal: ")
    
    # Create goal entry
    timestamp = get_timestamp()
    goal_line = f"[GOAL] | {timestamp} | Student: {name} | Goal: {goal}\n"
    
    # Save to file
    with open("improvements.txt", "a") as file:
        file.write(goal_line)
    
    print("\nImprovement goal saved successfully!")
    
    # Check progress toward homework target
    check_goal_progress()

def check_goal_progress():
    """Check progress toward 3-5 goals target"""
    if not os.path.exists("improvements.txt"):
        goals_count = 0
    else:
        with open("improvements.txt", "r") as file:
            goals_count = len(file.readlines())
    
    print(f"\nProgress: {goals_count}/5 improvement goals")
    
    if goals_count < 3:
        print("Remember: You need at least 3 goals for homework!")
    elif goals_count >= 3 and goals_count <= 5:
        print("Great! You're on track for homework completion.")
    else:
        print("Excellent! You've exceeded the homework target.")

def view_improvement_goals():
    """Feature F6: View Improvement Goals"""
    print("\n--- IMPROVEMENT GOALS ---")
    
    if not os.path.exists("improvements.txt"):
        print("No improvement goals found.")
        check_goal_progress()
        return
    
    with open("improvements.txt", "r") as file:
        goals = file.readlines()
    
    if not goals:
        print("No improvement goals found.")
        check_goal_progress()
        return
    
    for i, goal in enumerate(goals, 1):
        parts = goal.strip().split(" | ")
        if len(parts) >= 4:
            print(f"\nGoal #{i}:")
            print(f"Time: {parts[1]}")
            print(f"{parts[2]}")     # Student name
            print(f"{parts[3]}")     # Goal
            print("-" * 30)
    
    check_goal_progress()

def class_dashboard():
    """Feature F7: Class Dashboard"""
    print("\n--- CLASS DASHBOARD ---")
    
    # Count reports
    reports_count = 0
    if os.path.exists("reports.txt"):
        with open("reports.txt", "r") as file:
            reports_count = len(file.readlines())
    
    # Count reviews
    reviews_count = 0
    if os.path.exists("reviews.txt"):
        with open("reviews.txt", "r") as file:
            reviews_count = len(file.readlines())
    
    # Count goals
    goals_count = 0
    if os.path.exists("improvements.txt"):
        with open("improvements.txt", "r") as file:
            goals_count = len(file.readlines())
    
    print(f"Total Reports: {reports_count}")
    print(f"Total Reviews: {reviews_count}")
    print(f"Total Improvement Goals: {goals_count}")
    
    # Simple progress bar for goals
    print("\nHomework Progress (Goals):")
    progress = min(goals_count, 5)
    bar = "█" * progress + "░" * (5 - progress)
    print(f"[{bar}] {goals_count}/5")
    
    print("\nOWASP Reference:")
    print("https://owasp.org/www-community/Vulnerability_Disclosure")

def main():
    """Main program loop"""
    print("Welcome to Day 13 Submission & Review System!")
    
    while True:
        show_menu()
        
        try:
            choice = input("Choose an option (1-8): ")
            
            if choice == "1":
                submit_report()
            elif choice == "2":
                view_all_reports()
            elif choice == "3":
                add_peer_review()
            elif choice == "4":
                view_all_reviews()
            elif choice == "5":
                add_improvement_goal()
            elif choice == "6":
                view_improvement_goals()
            elif choice == "7":
                class_dashboard()
            elif choice == "8":
                print("\nThank you for using the system!")
                print("All your data is saved in text files.")
                break
            else:
                print("Invalid choice! Please enter 1-8.")
                
        except KeyboardInterrupt:
            print("\n\nExiting program...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()