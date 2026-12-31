"""Player name validation."""

MAX_NAME_LENGTH = 15


class Player:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):

        if not isinstance(value, str):
            raise ValueError("Name must be a string.")

        cleaned = " ".join(value.split())

        if not cleaned:
            raise ValueError("Please enter your name.")

        if len(cleaned) > MAX_NAME_LENGTH:
            raise ValueError(
                f"Name must be at most {MAX_NAME_LENGTH} characters."
            )

        if not all(ch.isalnum() or ch in " _-" for ch in cleaned):
            raise ValueError(
                "Use only letters, numbers, spaces, - and _."
            )

        if not any(ch.isalnum() for ch in cleaned):
            raise ValueError(
                "Name needs at least one letter or number."
            )

        self._name = cleaned
