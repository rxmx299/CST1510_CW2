class RepositoryRecord:

    def __init__(self, values):
        self.values = values

    def validate(self):
        name = self.values.get("repository", "")

        if not isinstance(name, str) or not name.strip():
            return False, "Repository name is required."

        if self.values.get("sector") not in ["Cybersecurity", "AI", "IT"]:
            return False, "Invalid technology sector."

        for column in ["stars", "forks", "open_issues"]:
            value = self.values.get(column)

            if type(value) is not int or value < 0:
                return False, f"{column} must be a non-negative integer."

        return True, "Valid repository data."