from random import randint
import requests
from datetime import datetime, timedelta

class Pokemon:
    pokemons = {}
    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer   
        self.pokemon_number = randint(1,1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.power = randint(10, 100)
        self.hp = randint(50, 100)
        self.last_feed_time = datetime.now()

        Pokemon.pokemons[pokemon_trainer] = self

    def ability(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data["abilities"][0]["ability"]["name"]
        else:
            return "Pikachu ability"

    
    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data["sprites"]["other"]["official-artwork"]["front_default"]
        else:
            return "https://imgbin.com/png/fchyigwZ/pikachu-pikachu-enjoying-a-mug-png"

    # Метод для получения имени покемона через API
    def get_name(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["forms"][0]["name"]
        else:
            return "Pikachu"

    # Метод класса для получения информации
    def info(self):
        return f"Имя твоего покеомона: {self.name}"

    # Метод класса для получения информации о покемоне
    def into(self):
        return f"Имя твоего покеомона: {self.name}\nСила твоего покемона: {self.power}\nЗдоровье твоего покемона: {self.hp}\nСпособность твоего покемона: {self.ability()}"

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def attack(self, enemy):
        if isinstance(enemy, Wizard):
            chance = randint(1, 5)

            if chance == 1:
                return "Покемон-волшебник применил щит в соажении"
            
        if enemy. hp > self. power:
            enemy. hp -= self. power
            return f"Сражение {self.pokemon_trainer} c {enemy.pokemon_trainer}"
        else:
            enemy. hp = 0
            return f"Противник (enemy.pokemon_trainer) повержен.\nПобедил {self.pokemon_trainer}!"

    def feed(self, feed_interval=60, hp_increase=10 ):
        current_time = datetime.now()
        delta_time = timedelta(seconds=feed_interval)
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Здоровье покемона увеличено. Текущее здоровье: {self.hp}"
        else:
            return f"Следующее время кормления покемона: {current_time+delta_time}"

        
class Wizard(Pokemon):
    def __init__(self, pokemon_trainer):
    # Наследование конструктора супер-класса
        super().__init__(pokemon_trainer)

    def attack(self, enemy):
        return super().attack(enemy)

    def feed(self):
            return super().feed(hp_increase=20)

class Fighter(Pokemon):
    def __init__(self, pokemon_trainer):
        # Наследование конструктора супер-класса
        super().__init__(pokemon_trainer)

    def attack(self, enemy):
        super_power = randint(5, 15)
        self. power += super_power
        result = super().attack(enemy)
        self. power -= super_power
        return result + f"\боец применил супер-атаку силой: {super_power}"

    def feed(self):
        return super().feed(feed_interval=30)
    

    
