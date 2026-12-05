import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

CSV_FILE = "study_log.csv"
DAY_NAMES = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


class StudySession:
    def __init__(self, day: int, subject: str, minutes: int):
        self.day = int(day)
        self.subject = subject.strip()
        self.minutes = int(minutes)

    def to_row(self) -> list:
        return [self.day, self.subject, self.minutes]


def prompt_valid_session() -> StudySession:
    while True:
        try:
            day = int(input("Enter day (1=Mon ... 7=Sun): ").strip())
            if day < 1 or day > 7:
                print("Day must be between 1 and 7.")
                continue

            subject = input("Enter subject: ").strip()
            if not subject:
                print("Subject cannot be empty.")
                continue

            minutes = int(input("Enter minutes studied (positive whole number): ").strip())
            if minutes <= 0:
                print("Minutes must be a positive whole number.")
                continue

            return StudySession(day, subject, minutes)
        except ValueError:
            print("Invalid input. Please enter whole numbers for day and minutes.")


def save_session_to_csv(session: StudySession, filename: str = CSV_FILE) -> None:
    file_exists = os.path.exists(filename) and os.path.getsize(filename) > 0
    try:
        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow(session.to_row())
        print(f"Saved session to {filename}.")
    except OSError as err:
        print(f"Error saving to {filename}: {err}")


def load_sessions_df(filename: str = CSV_FILE) -> pd.DataFrame | None:
    if not os.path.exists(filename):
        print(f"File '{filename}' not found.")
        return None
    try:
        df = pd.read_csv(filename)
        if df.empty:
            print(f"'{filename}' has no recorded sessions yet.")
            return None
        df["day"] = pd.to_numeric(df["day"], errors="coerce")
        df["minutes"] = pd.to_numeric(df["minutes"], errors="coerce")
        df["subject"] = df["subject"].astype(str).str.strip()
        df = df.dropna(subset=["day", "subject", "minutes"]).copy()
        df["day"] = df["day"].astype(int)
        df["minutes"] = df["minutes"].astype(int)
        df = df[(df["day"].between(1, 7)) & (df["minutes"] > 0)]
        if df.empty:
            print(f"No valid session rows found in '{filename}'.")
            return None
        return df.reset_index(drop=True)
    except (pd.errors.EmptyDataError, pd.errors.ParserError, OSError) as err:
        print(f"Could not read '{filename}': {err}")
        return None


def view_saved_sessions(filename: str = CSV_FILE) -> None:
    df = load_sessions_df(filename)
    if df is None:
        return
    display_df = df.copy()
    display_df["day_label"] = display_df["day"].map(
        lambda d: f"{d} ({DAY_NAMES.get(d, 'Unknown')})"
    )
    print("\n--- Saved Study Sessions ---")
    print(display_df[["day_label", "subject", "minutes"]].to_string(index=False))


def show_summary(filename: str = CSV_FILE) -> None:
    df = load_sessions_df(filename)
    if df is None:
        return

    minutes_arr = df["minutes"].to_numpy()
    total_minutes = int(np.sum(minutes_arr))
    avg_minutes = float(np.mean(minutes_arr))
    longest_session = int(np.max(minutes_arr))

    by_subject = (
        df.groupby("subject", as_index=False)["minutes"]
        .sum()
        .sort_values(by="minutes", ascending=False)
    )

    by_day = (
        df.groupby("day", as_index=False)["minutes"]
        .sum()
        .sort_values(by="day", ascending=True)
    )
    by_day["day_name"] = by_day["day"].map(lambda d: DAY_NAMES.get(d, f"Day {d}"))

    print("\n--- Study Time Summary ---")
    print(f"Total study time: {total_minutes} minutes")
    print(f"Average minutes per session: {avg_minutes:.2f} minutes")
    print(f"Longest session: {longest_session} minutes")

    print("\n--- Total Minutes by Subject ---")
    print(by_subject.to_string(index=False))

    print("\n--- Total Minutes by Day (Day Order) ---")
    print(by_day[["day", "day_name", "minutes"]].to_string(index=False))
def display_charts(filename: str = CSV_FILE) -> None:
    df = load_sessions_df(filename)
    if df is None:
        return

    try:
        # 1. Bar chart of total minutes by subject
        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )

        plt.figure(figsize=(8, 5))
        sns.barplot(data=by_subject, x="subject", y="minutes")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("subject_minutes_bar.png", dpi=150)
        plt.show()
        plt.close()

        # 2. Line chart of total minutes by recorded day in day order
        by_day = (
            df.groupby("day", as_index=False)["minutes"]
            .sum()
            .sort_values(by="day", ascending=True)
        )
        by_day["day_label"] = by_day["day"].map(
            lambda d: f"{d} ({DAY_NAMES.get(d, f'Day {d}')[:3]})"
        )

        plt.figure(figsize=(8, 5))
        plt.plot(by_day["day_label"], by_day["minutes"], marker="o")
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day of Week")
        plt.ylabel("Total Minutes")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        plt.savefig("daily_minutes_line.png", dpi=150)
        plt.show()
        plt.close()

        print("Charts saved as 'subject_minutes_bar.png' and 'daily_minutes_line.png'.")
    except Exception as err:
        print(f"Error generating charts: {err}")
def main() -> None:
    while True:
        print("\n=== Weekly Study Time Tracker ===")
        print("1. Add a session")
        print("2. View saved sessions")
        print("3. Show a summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            session = prompt_valid_session()
            save_session_to_csv(session)
        elif choice == "2":
            view_saved_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker. Good luck with your studies!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()