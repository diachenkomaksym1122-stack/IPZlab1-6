
from datetime import date

class Person:
    def __init__(self, surname: str, first_name: str, birth_date: str, nickname: str = None):
        self.surname = surname
        self.first_name = first_name
        self.nickname = nickname

        # Parse birth_date from string "YYYY-MM-DD"
        year, month, day = map(int, birth_date.split("-"))
        self.birth_date = date(year, month, day)

    def get_age(self) -> str:
        today = date.today()
        age = today.year - self.birth_date.year

        # adjust if birthday hasn't occurred yet this year
        if (today.month, today.day) < (self.birth_date.month, self.birth_date.day):
            age -= 1

        return str(age)

    def get_fullname(self) -> str:
        return f"{self.surname} {self.first_name}"


def modifier(filename):
    persons = []

    # Read file
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    header = lines[0].strip().split(",")

    # Expecting: surname,first_name,nickname,birth_date
    data_lines = lines[1:]

    for line in data_lines:
        parts = line.strip().split(",")

        surname = parts[0]
        first_name = parts[1]
        nickname = parts[2] if parts[2] else None
        birth_date = parts[3]

        person = Person(surname, first_name, birth_date, nickname)
        persons.append(person)

    # Modify header
    new_header = header.copy()
    new_header.insert(2, "fullname")
    new_header.append("age")

    # Write modified file
    with open("modified_" + filename, "w", encoding="utf-8") as f:
        f.write(",".join(new_header) + "\n")

        for p, line in zip(persons, data_lines):
            parts = line.strip().split(",")

            fullname = p.get_fullname()
            age = p.get_age()

            parts.insert(2, fullname)
            parts.append(age)

            f.write(",".join(parts) + "\n")


if __name__ == "__main__":
    # Example usage
    modifier("contacts.csv")
