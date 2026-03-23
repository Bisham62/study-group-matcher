class Student:
    def __init__(self, name, subject, level, availability):
        self.name = name
        self.subject = subject
        self.level = level
        self.availability = availability

    def __repr__(self):
        return f"{self.name} ({self.level}, {self.subject}, {self.availability})"
