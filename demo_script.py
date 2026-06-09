# Demo script to show program working with sample outputs
import os
import datetime

# Create sample data files
def create_sample_data():
    # Sample reports
    reports_data = """[REPORT #1] | 2026-06-08 10:30 | Student: Ravi | Scope: testphp.vulnweb.com | Tools: nmap, subfinder | Finding: MySQL 5.0 exposed on port 3306 | Impact: Database could be accessed without authentication
[REPORT #2] | 2026-06-08 11:15 | Student: Priya | Scope: 192.168.1.1-100 | Tools: nmap, burpsuite | Finding: SSH weak password on multiple hosts | Impact: Remote access possible with brute force
[REPORT #3] | 2026-06-08 14:20 | Student: Karthik | Scope: company-website.com | Tools: dirb, nikto | Finding: Admin panel accessible without authentication | Impact: Full website control possible"""

    # Sample reviews
    reviews_data = """[REVIEW] | 2026-06-08 11:00 | For Report #1 | Reviewer: Priya | Well done: Clear scope defined and good tool selection | Improve: Add CVE reference for MySQL version | Score: 7/10
[REVIEW] | 2026-06-08 12:30 | For Report #2 | Reviewer: Karthik | Well done: Good impact assessment | Improve: Include remediation steps | Score: 8/10
[REVIEW] | 2026-06-08 15:00 | For Report #1 | Reviewer: Instructor | Well done: Excellent technical detail | Improve: Consider business impact more | Score: 9/10"""

    # Sample improvement goals
    goals_data = """[GOAL] | 2026-06-08 16:00 | Student: Ravi | Goal: Learn to reference CVE database for vulnerability research
[GOAL] | 2026-06-08 16:30 | Student: Priya | Goal: Practice writing clear remediation recommendations
[GOAL] | 2026-06-08 17:00 | Student: Karthik | Goal: Improve business impact analysis skills
[GOAL] | 2026-06-08 17:15 | Student: Ravi | Goal: Study OWASP Top 10 vulnerabilities in detail"""

    with open("reports.txt", "w") as f:
        f.write(reports_data)
    
    with open("reviews.txt", "w") as f:
        f.write(reviews_data)
    
    with open("improvements.txt", "w") as f:
        f.write(goals_data)

if __name__ == "__main__":
    create_sample_data()
    print("Sample data created!")
    print("Now run: python main.py")