"""The short answers that the shop writes by hand."""


class Faq:
    def __init__(self, answers):
        self.answers = answers

    def search(self, query, limit=3):
        return [answer for asked, answer in self.answers.items() if query.lower() in asked.lower()][:limit]
