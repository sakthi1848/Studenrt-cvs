"""Interactive Student CV Builder in Python."""


def prompt_non_empty(label):
    """Prompt until a non-empty string is entered."""
    while True:
        value = input(label).strip()
        if value:
            return value
        print("This field cannot be empty.")


def prompt_list(label):
    """Prompt comma-separated items and return a cleaned list."""
    raw = input(label).strip()
    return [item.strip() for item in raw.split(",") if item.strip()]


def format_cv(cv):
    """Return a formatted text representation of the student CV."""
    lines = [
        "=" * 48,
        f"CURRICULUM VITAE - {cv['name'].upper()}",
        "=" * 48,
        f"Email     : {cv['email']}",
        f"Phone     : {cv['phone']}",
        f"Education : {cv['education']}",
        "",
        "Skills:",
        *([f"  - {s}" for s in cv["skills"]] or ["  - None listed"]),
        "",
        "Projects:",
        *([f"  - {p}" for p in cv["projects"]] or ["  - None listed"]),
        "",
        "Achievements:",
        *([f"  - {a}" for a in cv["achievements"]] or ["  - None listed"]),
        "=" * 48,
    ]
    return "\n".join(lines)


def main():
    print("=== Student CV Generator ===")
    cv = {
        "name": prompt_non_empty("Full Name: "),
        "email": prompt_non_empty("Email: "),
        "phone": prompt_non_empty("Phone: "),
        "education": prompt_non_empty("Education (Degree & College): "),
        "skills": prompt_list("Skills (comma-separated): "),
        "projects": prompt_list("Projects (comma-separated): "),
        "achievements": prompt_list("Achievements (comma-separated): "),
    }
    print("\n" + format_cv(cv))


if __name__ == "__main__":
    main()
