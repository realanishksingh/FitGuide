import csv
import os
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# FILE STORAGE
# All CSV files are stored in the same folder as this script.
# ---------------------------------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PROFILE_FILE = os.path.join(BASE_DIR, "profiles.csv")
WORKOUT_FILE = os.path.join(BASE_DIR, "workout_logs.csv")
PROGRESS_FILE = os.path.join(BASE_DIR, "progress.csv")

2
def save_profile(user):
    """Save a profile permanently in profiles.csv."""
    fieldnames = [
        "name", "age", "sex", "height",
        "weight", "goal", "experience"
    ]

    file_is_empty = (
        not os.path.exists(PROFILE_FILE)
        or os.path.getsize(PROFILE_FILE) == 0
    )

    with open(PROFILE_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if file_is_empty:
            writer.writeheader()

        writer.writerow(user)

    print("\nProfile saved successfully to profiles.csv")


def load_profile():
    """Load the most recently saved profile when the program starts."""
    if not os.path.exists(PROFILE_FILE):
        return None

    try:
        with open(PROFILE_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            profiles = list(reader)

        if not profiles:
            return None

        user = profiles[-1]

        user["age"] = int(user["age"])
        user["height"] = float(user["height"])
        user["weight"] = float(user["weight"])

        print("\nPrevious profile loaded successfully!")
        print("Welcome back,", user["name"])
        return user

    except (OSError, ValueError, KeyError, TypeError) as error:
        print("\nCould not load the saved profile:", error)
        return None


def create_profile():
    print("\n========== CREATE PROFILE ==========")

    name = input("Enter your name: ").strip()

    while True:
        try:
            age = int(input("Enter your age: "))
            if age > 0:
                break
            print("Age must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    sex = input("Enter your sex: ").strip()

    print("\nSelect your fitness goal:")
    print("1. Muscle Gain")
    print("2. Weight Loss")
    print("3. General Fitness")

    while True:
        goal_choice = input("Enter your choice (1-3): ").strip()

        if goal_choice == "1":
            goal = "Muscle Gain"
            break
        elif goal_choice == "2":
            goal = "Weight Loss"
            break
        elif goal_choice == "3":
            goal = "General Fitness"
            break
        print("Please enter a valid choice (1-3).")

    print("\nSelect your fitness experience:")
    print("1. Beginner")
    print("2. Intermediate")
    print("3. Advanced")

    while True:
        experience_choice = input("Enter your choice (1-3): ").strip()

        if experience_choice == "1":
            experience = "Beginner"
            break
        elif experience_choice == "2":
            experience = "Intermediate"
            break
        elif experience_choice == "3":
            experience = "Advanced"
            break
        print("Please enter a valid choice (1-3).")

    while True:
        try:
            height = float(input("Enter your height in cm: "))
            if height > 0:
                break
            print("Height must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            weight = float(input("Enter your weight in kg: "))
            if weight > 0:
                break
            print("Weight must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    user = {
        "name": name,
        "age": age,
        "sex": sex,
        "height": height,
        "weight": weight,
        "goal": goal,
        "experience": experience
    }

    # Save profile immediately so it remains available after closing Python.
    save_profile(user)
    return user


def view_profile(user):
    print("\n========== YOUR PROFILE ==========")
    print("Name:", user["name"])
    print("Age:", user["age"])
    print("Sex:", user["sex"])
    print("Height:", user["height"], "cm")
    print("Weight:", user["weight"], "kg")
    print("Goal:", user["goal"])
    print("Experience:", user["experience"])


def fitness_analysis(user):
    print("\n========== FITNESS ANALYSIS ==========")

    height_m = user["height"] / 100
    weight = user["weight"]
    bmi = weight / (height_m ** 2)

    print("Name:", user["name"])
    print("Goal:", user["goal"])
    print("Experience:", user["experience"])
    print("BMI:", round(bmi, 2))

    if bmi < 18.5:
        category = "Below the standard BMI range"
    elif bmi < 25:
        category = "Within the standard BMI range"
    elif bmi < 30:
        category = "Above the standard BMI range"
    else:
        category = "Higher BMI range"

    print("Category:", category)


def workout_plan(user):
    print("\n========== WORKOUT PLAN ==========")

    goal = user["goal"]
    experience = user["experience"]

    print("\nGoal:", goal)
    print("Experience:", experience)

    if goal == "Muscle Gain":
        if experience == "Beginner":
            exercises = [
                "Bodyweight Squats",
                "Push-Ups",
                "Lat Pulldown",
                "Seated Cable Row",
                "Dumbbell Shoulder Press",
                "Dumbbell Biceps Curl",
                "Triceps Pushdown"
            ]
        elif experience == "Intermediate":
            exercises = [
                "Barbell Squat",
                "Bench Press",
                "Lat Pulldown",
                "Seated Cable Row",
                "Shoulder Press",
                "Dumbbell Biceps Curl",
                "Triceps Pushdown"
            ]
        else:
            exercises = [
                "Squat",
                "Bench Press",
                "Deadlift",
                "Pull-Ups",
                "Overhead Press",
                "Barbell Curl",
                "Triceps Extension"
            ]

    elif goal == "Weight Loss":
        exercises = [
            "Brisk Walking",
            "Bodyweight Squats",
            "Push-Ups",
            "Step-Ups",
            "Lunges",
            "Plank",
            "Light Cycling"
        ]
    else:
        exercises = [
            "Bodyweight Squats",
            "Push-Ups",
            "Walking",
            "Plank",
            "Lunges",
            "Light Cycling",
            "Stretching"
        ]

    print("\nRecommended Exercises:")
    for number, exercise in enumerate(exercises, start=1):
        print(f"{number}. {exercise}")


def nutrition_plan(user):
    print("\n========== NUTRITION PLAN ==========")

    goal = user["goal"]
    print("Name:", user["name"])
    print("Fitness Goal:", goal)
    print("\nGeneral Balanced Meal Suggestions")

    if goal == "Muscle Gain":
        print("\nBreakfast:")
        print("- Milk or curd, oats, fruit, or eggs if preferred")
        print("\nLunch:")
        print("- Roti or rice")
        print("- Dal, rajma, chole, paneer, or another protein source")
        print("- Vegetables and curd")
        print("\nEvening Snack:")
        print("- Fruit, roasted chana, nuts, or curd")
        print("\nDinner:")
        print("- Roti or rice")
        print("- Dal, paneer, soy, or another protein source")
        print("- Vegetables")

    elif goal == "Weight Loss":
        print("\nBreakfast:")
        print("- Poha, oats, eggs if preferred, or another balanced option")
        print("\nLunch:")
        print("- Roti or rice")
        print("- Dal, rajma, chole, paneer, or another protein source")
        print("- Vegetables and curd")
        print("\nEvening Snack:")
        print("- Fruit, roasted chana, or curd")
        print("\nDinner:")
        print("- A balanced meal with grains, protein, and vegetables")

    else:
        print("\nBreakfast:")
        print("- Choose a balanced meal with grains, protein, and fruit")
        print("\nLunch:")
        print("- Roti or rice, dal, vegetables, and curd")
        print("\nEvening Snack:")
        print("- Fruit, nuts, roasted chana, or another available snack")
        print("\nDinner:")
        print("- Include grains, a protein source, and vegetables")

    print("\nGeneral Tips:")
    print("- Eat regular, balanced meals.")
    print("- Drink water throughout the day.")
    print("- Include different food groups.")
    print("- Eat enough to support growth, study, and activity.")
    print("- Adjust meals to your hunger, preferences, and needs.")
    print("- These suggestions are educational, not a medical diet.")


def weekly_schedule(user):
    print("\n========== WEEKLY WORKOUT SCHEDULE ==========")

    goal = user["goal"]
    experience = user["experience"]

    print("Goal:", goal)
    print("Experience:", experience)

    if experience == "Beginner":
        schedule = {
            "Monday": "Full Body Workout",
            "Tuesday": "Light Activity / Walking",
            "Wednesday": "Full Body Workout",
            "Thursday": "Light Activity / Walking",
            "Friday": "Rest",
            "Saturday": "Full Body Workout",
            "Sunday": "Rest / Light Activity"
        }
    elif experience == "Intermediate":
        schedule = {
            "Monday": "Upper Body",
            "Tuesday": "Lower Body",
            "Wednesday": "Light Activity / Recovery",
            "Thursday": "Upper Body",
            "Friday": "Rest",
            "Saturday": "Lower Body",
            "Sunday": "Rest / Light Activity"
        }
    else:
        schedule = {
            "Monday": "Upper Body",
            "Tuesday": "Lower Body",
            "Wednesday": "Recovery / Light Activity",
            "Thursday": "Upper Body",
            "Friday": "Rest",
            "Saturday": "Lower Body",
            "Sunday": "Recovery / Light Activity"
        }

    print("\nYour Weekly Schedule:")
    for day, activity in schedule.items():
        print(f"{day}: {activity}")


def exercise_library():
    exercises = [
        {
            "name": "Push-Up",
            "muscle": "Chest, Shoulders, Triceps",
            "equipment": "No Equipment",
            "difficulty": "Beginner"
        },
        {
            "name": "Bodyweight Squat",
            "muscle": "Legs",
            "equipment": "No Equipment",
            "difficulty": "Beginner"
        },
        {
            "name": "Lat Pulldown",
            "muscle": "Back, Biceps",
            "equipment": "Cable Machine",
            "difficulty": "Beginner"
        },
        {
            "name": "Seated Cable Row",
            "muscle": "Back, Biceps",
            "equipment": "Cable Machine",
            "difficulty": "Beginner"
        },
        {
            "name": "Dumbbell Shoulder Press",
            "muscle": "Shoulders, Triceps",
            "equipment": "Dumbbells",
            "difficulty": "Beginner"
        },
        {
            "name": "Dumbbell Biceps Curl",
            "muscle": "Biceps",
            "equipment": "Dumbbells",
            "difficulty": "Beginner"
        },
        {
            "name": "Triceps Pushdown",
            "muscle": "Triceps",
            "equipment": "Cable Machine",
            "difficulty": "Beginner"
        },
        {
            "name": "Bench Press",
            "muscle": "Chest, Shoulders, Triceps",
            "equipment": "Barbell and Bench",
            "difficulty": "Intermediate"
        },
        {
            "name": "Barbell Squat",
            "muscle": "Legs, Core",
            "equipment": "Barbell",
            "difficulty": "Intermediate"
        },
        {
            "name": "Plank",
            "muscle": "Core",
            "equipment": "No Equipment",
            "difficulty": "Beginner"
        }
    ]

    print("\n========== EXERCISE LIBRARY ==========")
    for number, exercise in enumerate(exercises, start=1):
        print(f"{number}. {exercise['name']}")

    while True:
        choice = input("\nEnter exercise number (1-10) or 0 to go back: ")

        if choice == "0":
            return

        if choice.isdigit():
            number = int(choice)

            if 1 <= number <= len(exercises):
                exercise = exercises[number - 1]

                print("\n========== EXERCISE DETAILS ==========")
                print("Exercise:", exercise["name"])
                print("Muscle:", exercise["muscle"])
                print("Equipment:", exercise["equipment"])
                print("Difficulty:", exercise["difficulty"])
                return

        print("Please enter a valid exercise number.")


def workout_log(user):
    print("\n========== LOG WORKOUT ==========")
    print("Name:", user["name"])

    print("\nSelect workout type:")
    print("1. Full Body")
    print("2. Upper Body")
    print("3. Lower Body")
    print("4. Cardio")
    print("5. Home Workout")

    workout_types = {
        "1": "Full Body",
        "2": "Upper Body",
        "3": "Lower Body",
        "4": "Cardio",
        "5": "Home Workout"
    }

    while True:
        choice = input("\nEnter workout type (1-5): ").strip()
        if choice in workout_types:
            workout_type = workout_types[choice]
            break
        print("Please enter a valid choice (1-5).")

    while True:
        try:
            duration = int(input("Enter workout duration in minutes: "))
            if duration > 0:
                break
            print("Duration must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

    workout = {
        "name": user["name"],
        "type": workout_type,
        "duration": duration
    }

    file_is_empty = (
        not os.path.exists(WORKOUT_FILE)
        or os.path.getsize(WORKOUT_FILE) == 0
    )

    with open(WORKOUT_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if file_is_empty:
            writer.writerow(["Name", "Workout Type", "Duration"])

        writer.writerow([
            workout["name"],
            workout["type"],
            workout["duration"]
        ])

    print("\n========== WORKOUT RECORDED ==========")
    print("Workout Type:", workout["type"])
    print("Duration:", workout["duration"], "minutes")
    print("Status: Saved successfully to workout_logs.csv")


def save_progress(user, current_weight, change):
    file_is_empty = (
        not os.path.exists(PROGRESS_FILE)
        or os.path.getsize(PROGRESS_FILE) == 0
    )

    with open(PROGRESS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if file_is_empty:
            writer.writerow([
                "Name",
                "Starting Weight",
                "Current Weight",
                "Weight Change"
            ])

        writer.writerow([
            user["name"],
            user["weight"],
            current_weight,
            round(change, 2)
        ])

    print("\nProgress saved successfully to progress.csv")


def track_progress(user):
    print("\n========== TRACK PROGRESS ==========")
    print("Name:", user["name"])
    print("Starting Weight:", user["weight"], "kg")

    while True:
        try:
            current_weight = float(
                input("Enter your current weight in kg: ")
            )

            if current_weight > 0:
                break
            print("Weight must be greater than 0.")

        except ValueError:
            print("Please enter a valid number.")

    change = current_weight - user["weight"]

    print("\n========== PROGRESS SUMMARY ==========")
    print("Starting Weight:", user["weight"], "kg")
    print("Current Weight:", current_weight, "kg")

    if change > 0:
        print("Change: +", round(change, 2), "kg")
    elif change < 0:
        print("Change:", round(change, 2), "kg")
    else:
        print("Change: No change")

    save_progress(user, current_weight, change)


def read_progress_records():
    """Read progress CSV and ignore its header, if it has one."""
    if not os.path.exists(PROGRESS_FILE):
        return []

    with open(PROGRESS_FILE, "r", newline="", encoding="utf-8") as file:
        records = list(csv.reader(file))

    if records and records[0] and records[0][0].strip().lower() == "name":
        records = records[1:]

    # Ignore blank or incomplete rows so old files do not crash the program.
    return [row for row in records if len(row) >= 4 and any(row)]


def view_progress():
    print("\n========== PROGRESS ANALYSIS ==========")

    try:
        records = read_progress_records()
    except OSError as error:
        print("Could not read progress data:", error)
        return

    if not records:
        print("\nNo progress records found.")
        print("Please record your progress first.")
        return

    print("\nTotal Progress Records:", len(records))
    print("\nProgress History:")

    for number, record in enumerate(records, start=1):
        print(f"\nRecord {number}")
        print("Name:", record[0])
        print("Starting Weight:", record[1], "kg")
        print("Current Weight:", record[2], "kg")
        print("Change:", record[3], "kg")

    try:
        first_record = records[0]
        last_record = records[-1]

        starting_weight = float(first_record[1])
        latest_weight = float(last_record[2])
        total_change = latest_weight - starting_weight

    except (ValueError, IndexError):
        print("\nSome saved progress data is invalid.")
        return

    print("\n========== OVERALL ANALYSIS ==========")
    print("Initial Weight:", starting_weight, "kg")
    print("Latest Weight:", latest_weight, "kg")

    if total_change > 0:
        print("Overall Change: +", round(total_change, 2), "kg")
    elif total_change < 0:
        print("Overall Change:", round(total_change, 2), "kg")
    else:
        print("Overall Change: No change")

    print("\nProgress analysis completed.")


def progress_graph():
    print("\n========== PROGRESS GRAPH ==========")

    try:
        records = read_progress_records()
    except OSError as error:
        print("Could not read progress data:", error)
        return

    if not records:
        print("\nNo progress records found.")
        print("Please record progress first.")
        return

    try:
        weights = [float(record[2]) for record in records]
    except (ValueError, IndexError):
        print("\nProgress data contains an invalid weight value.")
        return

    record_numbers = list(range(1, len(weights) + 1))

    plt.figure(figsize=(8, 5))
    plt.plot(record_numbers, weights, marker="o")
    plt.title("FitGuide Weight Progress")
    plt.xlabel("Progress Record")
    plt.ylabel("Weight (kg)")
    plt.xticks(record_numbers)
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def display_menu():
    print("\n======================================")
    print("              FITGUIDE")
    print("======================================")

    print("1. Create Profile")
    print("2. View Profile")
    print("3. Fitness Analysis")
    print("4. Workout Plan")
    print("5. Nutrition Plan")
    print("6. Weekly Schedule")
    print("7. Exercise Library")
    print("8. Log Workout")
    print("9. Track Progress")
    print("10. View Progress Analysis")
    print("11. Progress Graph")
    print("12. Exit")


def main():
    print("Welcome to FitGuide!")

    # Automatically load the last saved profile on every program start.
    user = load_profile()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            user = create_profile()
            print("\nProfile created successfully!")

        elif choice == "2":
            if user is not None:
                view_profile(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "3":
            if user is not None:
                fitness_analysis(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "4":
            if user is not None:
                workout_plan(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "5":
            if user is not None:
                nutrition_plan(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "6":
            if user is not None:
                weekly_schedule(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "7":
            exercise_library()

        elif choice == "8":
            if user is not None:
                workout_log(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "9":
            if user is not None:
                track_progress(user)
            else:
                print("\nPlease create your profile first.")

        elif choice == "10":
            view_progress()

        elif choice == "11":
            progress_graph()

        elif choice == "12":
            print("\nThank you for using FitGuide!")
            print("Your saved CSV data will remain in the project folder.")
            break

        else:
            print("\nPlease enter a valid menu choice.")


if __name__ == "__main__":
    main()