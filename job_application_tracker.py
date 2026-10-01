
import json
import os
from datetime import datetime


FILE_NAME = "jobs.json"


# --------------------------------------------------
# Load jobs from JSON file
# --------------------------------------------------

def load_jobs():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


# --------------------------------------------------
# Save jobs to JSON file
# --------------------------------------------------

def save_jobs(jobs):
    with open(FILE_NAME, "w") as file:
        json.dump(jobs, file, indent=4)


# --------------------------------------------------
# Add a new job application
# --------------------------------------------------

def add_job(jobs):

    print("\n========== ADD JOB APPLICATION ==========")

    company = input("Company name: ")
    role = input("Job role: ")
    location = input("Location: ")
    job_link = input("Job link: ")

    print("\nStatus options:")
    print("1. Applied")
    print("2. Interview")
    print("3. Selected")
    print("4. Rejected")
    print("5. Pending")

    status_choice = input("Choose status (1-5): ")

    status_dict = {
        "1": "Applied",
        "2": "Interview",
        "3": "Selected",
        "4": "Rejected",
        "5": "Pending"
    }

    status = status_dict.get(status_choice, "Applied")

    application = {
        "id": len(jobs) + 1,
        "company": company,
        "role": role,
        "location": location,
        "job_link": job_link,
        "status": status,
        "date_applied": datetime.now().strftime("%Y-%m-%d")
    }

    jobs.append(application)

    save_jobs(jobs)

    print("\nJob application added successfully!")


# --------------------------------------------------
# View all applications
# --------------------------------------------------

def view_jobs(jobs):

    print("\n========== ALL JOB APPLICATIONS ==========")

    if not jobs:
        print("No job applications found.")
        return

    for job in jobs:

        print("\n-----------------------------------")
        print("ID       :", job["id"])
        print("Company  :", job["company"])
        print("Role     :", job["role"])
        print("Location :", job["location"])
        print("Status   :", job["status"])
        print("Applied  :", job["date_applied"])
        print("Link     :", job["job_link"])

    print("-----------------------------------")


# --------------------------------------------------
# Search applications
# --------------------------------------------------

def search_jobs(jobs):

    print("\n========== SEARCH JOBS ==========")

    keyword = input("Enter company or role to search: ").lower()

    found = False

    for job in jobs:

        if (keyword in job["company"].lower()
                or keyword in job["role"].lower()):

            print("\n-----------------------------------")
            print("ID      :", job["id"])
            print("Company :", job["company"])
            print("Role    :", job["role"])
            print("Status  :", job["status"])
            print("Applied :", job["date_applied"])

            found = True

    if not found:
        print("No matching applications found.")


# --------------------------------------------------
# Update application status
# --------------------------------------------------

def update_status(jobs):

    print("\n========== UPDATE STATUS ==========")

    try:
        job_id = int(input("Enter application ID: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for job in jobs:

        if job["id"] == job_id:

            print("\nCurrent status:", job["status"])

            print("\n1. Applied")
            print("2. Interview")
            print("3. Selected")
            print("4. Rejected")
            print("5. Pending")

            choice = input("Choose new status: ")

            status_dict = {
                "1": "Applied",
                "2": "Interview",
                "3": "Selected",
                "4": "Rejected",
                "5": "Pending"
            }

            if choice in status_dict:

                job["status"] = status_dict[choice]

                save_jobs(jobs)

                print("Status updated successfully!")

            else:
                print("Invalid status.")

            return

    print("Application ID not found.")


# --------------------------------------------------
# Delete application
# --------------------------------------------------

def delete_job(jobs):

    print("\n========== DELETE APPLICATION ==========")

    try:
        job_id = int(input("Enter application ID: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for job in jobs:

        if job["id"] == job_id:

            jobs.remove(job)

            # Re-number IDs
            for index, application in enumerate(jobs, start=1):
                application["id"] = index

            save_jobs(jobs)

            print("Application deleted successfully!")

            return

    print("Application ID not found.")


# --------------------------------------------------
# Application statistics
# --------------------------------------------------

def show_statistics(jobs):

    print("\n========== APPLICATION STATISTICS ==========")

    if not jobs:
        print("No applications available.")
        return

    total = len(jobs)

    applied = 0
    interview = 0
    selected = 0
    rejected = 0
    pending = 0

    for job in jobs:

        if job["status"] == "Applied":
            applied += 1

        elif job["status"] == "Interview":
            interview += 1

        elif job["status"] == "Selected":
            selected += 1

        elif job["status"] == "Rejected":
            rejected += 1

        elif job["status"] == "Pending":
            pending += 1

    print("Total Applications :", total)
    print("Applied             :", applied)
    print("Interviews          :", interview)
    print("Selected            :", selected)
    print("Rejected            :", rejected)
    print("Pending             :", pending)


# --------------------------------------------------
# Main menu
# --------------------------------------------------

def main():

    jobs = load_jobs()

    while True:

        print("\n")
        print("========================================")
        print("       JOB APPLICATION TRACKER")
        print("========================================")

        print("1. Add Job Application")
        print("2. View All Applications")
        print("3. Search Applications")
        print("4. Update Application Status")
        print("5. Delete Application")
        print("6. Application Statistics")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            add_job(jobs)

        elif choice == "2":
            view_jobs(jobs)

        elif choice == "3":
            search_jobs(jobs)

        elif choice == "4":
            update_status(jobs)

        elif choice == "5":
            delete_job(jobs)

        elif choice == "6":
            show_statistics(jobs)

        elif choice == "7":
            print("\nThank you for using Job Application Tracker!")
            break

        else:
            print("\nInvalid choice. Please try again.")


# --------------------------------------------------
# Start program
# --------------------------------------------------

if __name__ == "__main__":
    main()
