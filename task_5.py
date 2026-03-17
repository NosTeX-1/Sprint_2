
class Results:

    def __init__(self, victories: int, draws: int, losses: int):
        self.victories = victories
        self.draws = draws
        self.losses = losses


class Football(Results):

    def number_of_wins(self):
        return f"Футбольных побед: {self.victories}"

    def number_of_draws(self):
        return f"Футбольных ничьих: {self.draws}"

    def number_of_losses(self):
        return f"Футбольных поражений: {self.losses}"

    def total_points(self):
        points = 3 * self.victories + self.draws
        return f"Общее количество очков: {points}"


class Hockey(Results):

    def number_of_wins(self):
        return f"Хоккейных побед: {self.victories}"

    def number_of_draws(self):
        return f"Хоккейных ничьих: {self.draws}"

    def number_of_losses(self):
        return f"Хоккейных поражений: {self.losses}"

    def total_points(self):
        points = 2 * self.victories + self.draws
        return f"Общее количество очков: {points}"



football_team = Football(2, 2, 2)
hockey_team = Hockey(2, 2, 2)


methods = ['number_of_wins', 'number_of_draws', 'number_of_losses', 'total_points']


# print(football_team.number_of_losses())
for team in (football_team, hockey_team):
    print(f'====Статистика {team.__class__.__name__} команды===')
    for method_name in methods:
        method = getattr(team, method_name)
        # Вызываем его и печатаем результат
        print(f"{method()}")

