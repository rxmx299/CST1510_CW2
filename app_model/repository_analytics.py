class RepositoryAnalytics:

    def __init__(self, df, sector):
        self.sector = sector
        self.data = df[df["sector"] == sector].copy()

    def count_repositories(self):
        return len(self.data)

    def average_stars(self):
        if self.data.empty:
            return 0

        return round(self.data["stars"].mean(), 2)

    def top_repositories(self):
        return self.data.sort_values(
            "stars", ascending=False
        ).head(10)

    def total_forks(self):
        return int(self.data["forks"].sum())

    def filter_repositories(self, language, minimum_stars):
        if language != "All":
            self.data = self.data[
                self.data["language"] == language
            ]

        self.data = self.data[
            self.data["stars"] >= minimum_stars
        ]