from datetime import date, timedelta


def read_past_data():
    try:
        with open("data.txt", "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []


def calculate_streak(lines, today):
    if not lines:
        print("🌱 First check-in! Starting your streak.\n")
        return 1

    last_line = lines[-1]
    last_date_str = last_line.split("|")[0].strip()
    last_date = date.fromisoformat(last_date_str)

    if today == last_date:
        print("⚠️ You already checked in today.\n")
        return len(lines)
    elif today - last_date == timedelta(days=1):
        print(f"🔥 Streak continues! Day {len(lines) + 1}.\n")
        return len(lines) + 1
    else:
        print("⛔ Streak broken. Starting a new streak today.\n")
        return 1


def get_user_inputs():
    mood = input(
        "How are you feeling today? (happy/sad/stressed/ok): "
    ).lower()

    if mood not in ["happy", "sad", "stressed", "ok"]:
        print("\nInvalid mood entered.")
        return None

    sleep = input("Did you sleep well? (yes/no): ").lower()
    exercise = input("Did you exercise today? (yes/no): ").lower()

    if sleep not in ["yes", "no"] or exercise not in ["yes", "no"]:
        print("\nInvalid sleep or exercise input.")
        return None

    return mood, sleep, exercise


def save_data(today, mood, sleep, exercise):
    with open("data.txt", "a") as file:
        file.write(
            f"{today.isoformat()} | Mood: {mood}, Sleep: {sleep}, Exercise: {exercise}\n"
        )


def give_suggestion(mood, sleep, exercise):
    print("\n--- Your Daily Suggestion ---")

    if mood in ["sad", "stressed"] and sleep == "no" and exercise == "no":
        print("You seem low today. Try resting well and doing something gentle.")
    elif mood in ["sad", "stressed"] and sleep == "no":
        print("Lack of sleep can affect mood. Try sleeping earlier tonight.")
    elif mood in ["sad", "stressed"] and exercise == "no":
        print("A little movement might help today.")
    elif mood == "happy" and sleep == "yes" and exercise == "yes":
        print("Great job! You’re taking good care of yourself.")
    else:
        print("Thanks for checking in. Try one small healthy habit today.")


def main():
    print("👋 Hello! I am Hariom.")
    print("Welcome to your Daily Check-in App\n")

    today = date.today()
    lines = read_past_data()
    streak = calculate_streak(lines, today)

    user_data = get_user_inputs()
    if not user_data:
        print("\nPlease restart the app and try again.")
        return

    mood, sleep, exercise = user_data

    save_data(today, mood, sleep, exercise)
    give_suggestion(mood, sleep, exercise)

    print(f"\n🔥 Current streak: {streak} day(s)")
    print("\n🌱 See you tomorrow. Take care!")


# Program starts here
main()
