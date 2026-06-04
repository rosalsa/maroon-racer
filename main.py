import sys
import os

if getattr(sys, 'frozen', False):
    _bundle = getattr(sys, '_MEIPASS', os.path.dirname(sys.executable))
    _panda_dir = os.path.join(_bundle, 'panda3d')
    os.environ['PATH'] = _bundle + os.pathsep + _panda_dir + os.pathsep + os.environ.get('PATH', '')
    if os.path.isdir(_panda_dir):
        try:
            os.add_dll_directory(_panda_dir)
            os.add_dll_directory(_bundle)
        except AttributeError:
            pass 
    os.chdir(_bundle)

from ursina import *
from ursina.prefabs.dropdown_menu import DropdownMenu, DropdownMenuButton
import random

FONT = "gui_assets/font/Knewave-Regular.ttf"

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except Exception:
        return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))


# Home
class HomePage(Entity):
    def __init__(self):
        super().__init__()

        print("Initializing Home Page")
        self.main_menu = Entity(
            parent=self,
            enabled=True,
        )

        Entity(
            model="quad",
            parent=self.main_menu,
            position=(0, 0, 1),
            scale=(200 / 12, 141 / 12),
            texture="gui_assets/home_bg.gif", 
        )

        Entity(
            parent=self.main_menu,
            model="quad",
            texture="gui_assets/logo.png",    
            position=(0, 2.5, 0),
            scale=(825 / 100, 466 / 100),
        )

        # Highscore
        hs = load_highscore()
        self.hs_text = Text(
            text=f"Best Score: {hs}",
            position=(0, 1.2, 0),
            scale=1.6,
            font=FONT,
            color=color.rgb(255, 200, 0),
            parent=self.main_menu,
            origin=(0, 0),
        )

        self.start_button = Button(
            text="Start Game",
            color=color.rgba(1, 1, 1, 0.8),
            scale=(5, 1),
            y=-0.1,
            parent=self.main_menu,
            radius=0.25,
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.8), 
        )
        self.start_button.text_entity.font = FONT
        self.start_button.text_entity.color = color.rgb(128/255, 0, 0)  
        self.start_button.on_click = self.start_game

        self.settings_button = Button(
            text="Settings",
            color=color.rgba(1, 1, 1, 0.8),
            scale=(5, 1),
            y=-1.3,
            parent=self.main_menu,
            radius=0.25,
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.8),  
        )
        self.settings_button.text_entity.font = FONT
        self.settings_button.text_entity.color = color.rgb(128/255, 0, 0)
        self.settings_button.on_click = self.show_settings

        self.quit_button = Button(
            text="Quit",
            color=color.rgba(1, 1, 1, 0.8),
            scale=(5, 1),
            y=-2.5,
            parent=self.main_menu,
            radius=0.25,
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.8), 
        )
        self.quit_button.text_entity.font = FONT
        self.quit_button.text_entity.color = color.red
        self.quit_button.on_click = application.quit

    def start_game(self):
        print("Start Game button clicked")
        self.disable()
        gameplay.enable()

    def show_settings(self):
        print("Settings button clicked")
        self.disable()
        settings_page.enable()

    def refresh_hs(self):
        self.hs_text.text = f"Best Score: {load_highscore()}"


# Settings Screen
class SettingPage(Entity):
    def __init__(self):
        super().__init__()

        print("Initializing Setting Page")
        self.game_settings = Entity(
            parent=self,
            enabled=True,
        )

        Entity(
            model="quad",
            parent=self.game_settings,
            position=(0, 0, 1),
            scale=(500 / 30, 283 / 30),
            texture="gui_assets/settings_bg.gif",  
        )

        Entity(
            parent=self.game_settings,
            model="quad",
            texture="gui_assets/logo.png", 
            position=(5, 3.4, 0),
            scale=(825 / 250, 466 / 250),
        )

        self.back_button = Button(
            text="Back",
            color=color.rgba(1, 1, 1, 0.8),
            scale=(3, 0.8),
            position=(-5, 3.4, 0),
            parent=self.game_settings,
            radius=0.25,
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.8), 
            enabled=False,
        )
        self.back_button.text_entity.font = FONT
        self.back_button.text_entity.color = color.rgb(128/255, 0, 0)  
        self.back_button.on_click = self.go_back

        self.container = Entity(
            model="quad",
            color=color.rgba(100/255, 0, 0, 0.6), 
            scale=(10, 5),
            position=(-1.5, 0, 0),
            enabled=False,
        )

        self.music_dropdown = DropdownMenu(
            "Music: On",
            buttons=[DropdownMenuButton("On"), DropdownMenuButton("Off")],
            position=(-5, 1.8, -0.02),
            scale=(7, 0.7),
            enabled=False,
        )
        self.music_dropdown.parent = self.game_settings

        self.volume_slider = Slider(
            min=0,
            max=100,
            default=100,
            position=(-3.8, 0, -0.01),
            text="Volume",
            scale=(10, 10),
            enabled=False,
        )
        self.volume_slider.parent = self.game_settings



    def enable(self):
        super().enable()
        self.back_button.enabled    = True
        self.container.enabled      = True
        self.music_dropdown.enabled = True
        self.volume_slider.enabled  = True

    def disable(self):
        super().disable()
        self.back_button.enabled    = False
        self.container.enabled      = False
        self.music_dropdown.enabled = False
        self.volume_slider.enabled  = False

    def go_back(self):
        print("Back button clicked")
        self.disable()
        home_page.enable()


# Gameplay
class GamePlay(Entity):
    def __init__(self):
        super().__init__()

        print("Initializing Game Play")
        self.gameplay_elements = []

        self.car = Entity(
            model="quad",
            texture="gameplay_assets/car",
            collider="box",
            scale=(1.1, 1.8),
            y=-3,
            enabled=False,
        )
        self.gameplay_elements.append(self.car)

        self.road_1 = Entity(
            model="quad", texture="gameplay_assets/road", scale=9, z=1, enabled=False  
        )
        self.road_2 = duplicate(self.road_1, y=9, enabled=False)
        self.pair = [self.road_1, self.road_2]
        self.gameplay_elements.extend(self.pair)

        self.enemies  = []
        self.coins    = []   
        self.spawning = False
        self.game_active = False

        # State fitur tambahan
        self.score      = 0
        self.coin_score = 0
        self.elapsed    = 0.0

        # --- Game Over Screen (UI layer) ---
        self.game_over_screen = Entity(parent=camera.ui, enabled=False)

        Entity(
            parent=self.game_over_screen,
            model="quad",
            color=color.rgba(0, 0, 0, 0.75),
            scale=(2, 2),
            z=1,
        )

        Text(
            text="GAME OVER",
            parent=self.game_over_screen,
            origin=(0, 0),
            y=0.12,
            scale=5,
            font=FONT,
            color=color.red,
            z=0,
        )

        # Skor di game over 
        self.go_score_text = Text(
            text="",
            parent=self.game_over_screen,
            origin=(0, 0),
            y=0.02,
            scale=2.2,
            font=FONT,
            color=color.rgb(255, 200, 0),
            z=0,
        )
        self.go_best_text = Text(
            text="",
            parent=self.game_over_screen,
            origin=(0, 0),
            y=-0.07,
            scale=1.8,
            font=FONT,
            color=color.white,
            z=0,
        )

        self.retry_button = Button(
            text="Play Again",
            parent=self.game_over_screen,
            y=-0.17,
            scale=(0.32, 0.08),
            color=color.rgba(1, 1, 1, 0.9),
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.9),  
            radius=0.15,
            z=0,
        )
        self.retry_button.text_entity.font = FONT
        self.retry_button.text_entity.color = color.rgb(128/255, 0, 0)  
        self.retry_button.on_click = self.retry

        self.menu_button = Button(
            text="Main Menu",
            parent=self.game_over_screen,
            y=-0.27,
            scale=(0.32, 0.08),
            color=color.rgba(1, 1, 1, 0.9),
            highlight_color=color.rgba(180/255, 30/255, 30/255, 0.9),  
            radius=0.15,
            z=0,
        )
        self.menu_button.text_entity.font = FONT
        self.menu_button.text_entity.color = color.rgb(128/255, 0, 0)  
        self.menu_button.on_click = self.go_to_menu

        # HUD skor
        self.hud = Entity(parent=camera.ui, enabled=False)
        self.score_text = Text(
            text="Score: 0",
            parent=self.hud,
            position=(-0.84, 0.46),
            scale=2.0,
            font=FONT,
            color=color.rgb(255, 200, 0),
        )
        self.coin_text = Text(
            text="Coins: 0",
            parent=self.hud,
            position=(-0.84, 0.38),
            scale=1.6,
            font=FONT,
            color=color.white,
        )
        self.speed_hud = Text(
            text="",
            parent=self.hud,
            position=(0.50, 0.46),
            scale=1.5,
            font=FONT,
            color=color.rgba(1, 1, 0.6, 0.9),
        )

    def newenemy(self):
        if not self.spawning:
            return
        val = random.uniform(-4 / 3.5, 3 / 3.5)
        new = Entity(
            model="quad",
            texture="gameplay_assets/enemy",
            x=2 * val / 3.5,
            y=25 / 3.5,
            enabled=True,
            scale=(1.0, 1.7),
            collider="box",
        )
        self.enemies.append(new)
        self.gameplay_elements.append(new)
        delay = max(0.4, 1.0 - self.elapsed * 0.01)
        invoke(self.newenemy, delay=delay)

    # Spawn koin
    def newcoin(self):
        if not self.spawning:
            return
        x = random.uniform(-2.0, 2.0)
        c = Entity(
            model="quad",
            texture="gameplay_assets/coin", 
            x=x,
            y=25 / 3.5,
            scale=(0.6, 0.6),
            collider="box",
            enabled=True,
        )
        self.coins.append(c)
        self.gameplay_elements.append(c)
        invoke(self.newcoin, delay=random.uniform(1.8, 3.5))

    def show_game_over(self):
        self.game_active = False
        self.spawning    = False
        self.hud.enabled = False

        # Hitung & simpan highscore
        total = self.score + self.coin_score * 10
        hs    = load_highscore()
        new_rec = ""
        if total > hs:
            save_highscore(total)
            hs = total
            new_rec = "  ★ New Record!"
        self.go_score_text.text = f"Score: {total}{new_rec}"
        self.go_best_text.text  = f"Best: {hs}  |  Coins: {self.coin_score}"

        self.game_over_screen.enabled = True

    def retry(self):
        self.game_over_screen.enabled = False
        # Reset posisi mobil
        self.car.x = 0
        self.car.y = -3
        # Reset jalan
        self.road_1.y = 0
        self.road_2.y = 9

        for enemy in self.enemies[:]:
            if enemy in self.gameplay_elements:
                self.gameplay_elements.remove(enemy)
            destroy(enemy)
        self.enemies.clear()
        for coin in self.coins[:]:
            if coin in self.gameplay_elements:
                self.gameplay_elements.remove(coin)
            destroy(coin)
        self.coins.clear()
        # Reset state 
        self.score      = 0
        self.coin_score = 0
        self.elapsed    = 0.0
        self.score_text.text = "Score: 0"
        self.coin_text.text  = "Coins: 0"
        self.hud.enabled = True
        home_page.refresh_hs()

        self.game_active = True
        self.spawning    = True
        invoke(self.newenemy, delay=1)
        invoke(self.newcoin,  delay=2) 

    def go_to_menu(self):
        self.game_over_screen.enabled = False
        self.disable()
        home_page.refresh_hs()
        home_page.enable()

    def enable(self):
        super().enable()
        print("Gameplay enabled")
        self.car.x = 0
        self.car.y = -3
        self.road_1.y = 0
        self.road_2.y = 9
        for element in self.gameplay_elements:
            element.enabled = True
        self.score      = 0
        self.coin_score = 0
        self.elapsed    = 0.0
        self.score_text.text = "Score: 0"
        self.coin_text.text  = "Coins: 0"
        self.speed_hud.text  = "Speed: 3.0"
        self.hud.enabled = True
        self.game_active = True
        if not self.spawning:
            self.spawning = True
            invoke(self.newenemy, delay=1) 
            invoke(self.newcoin,  delay=2)  

    def disable(self):
        self.spawning    = False 
        self.game_active = False
        self.hud.enabled = False
        for enemy in self.enemies[:]:
            if enemy in self.gameplay_elements:
                self.gameplay_elements.remove(enemy)
            destroy(enemy)
        self.enemies.clear()
        for coin in self.coins[:]:
            if coin in self.gameplay_elements:
                self.gameplay_elements.remove(coin)
            destroy(coin)
        self.coins.clear()
        super().disable()
        print("Gameplay disabled")
        for element in self.gameplay_elements:
            element.enabled = False

    def control_car(self):
        # WASD + Arrow Keys
        dx = held_keys["right arrow"] + held_keys["d"] - held_keys["left arrow"] - held_keys["a"]
        dy = held_keys["up arrow"]    + held_keys["w"] - held_keys["down arrow"]  - held_keys["s"]
        self.car.x = clamp(self.car.x + dx * 5 * time.dt, -2.2, 2.2)
        self.car.y = clamp(self.car.y + dy * 2 * time.dt, -4.2, 4.2)

    def move_roads(self):
        road_speed = 3 + (self.elapsed // 10) * 0.8  
        for road in self.pair:
            road.y -= road_speed * time.dt
            if road.y < -9:
                road.y += 18
        self.speed_hud.text = f"Speed: {road_speed:.1f}"

    def move_enemies(self):
        road_speed = 3 + (self.elapsed // 10) * 0.8
        for enemy in self.enemies[:]:
            if not enemy:
                continue
            if enemy.x < 0:
                enemy.y -= (road_speed + 2) * time.dt
            else:
                enemy.y -= road_speed * time.dt
            if enemy.y < -15:
                if enemy in self.enemies:
                    self.enemies.remove(enemy)
                if enemy in self.gameplay_elements:
                    self.gameplay_elements.remove(enemy)
                destroy(enemy)
            elif enemy in self.enemies:
                dx = abs(self.car.x - enemy.x)
                dy = abs(self.car.y - enemy.y)
                if dx < 0.5 and dy < 0.7:
                    print("Collision detected! Game Over")
                    self.show_game_over()
                    return

    # Gerak koin
    def move_coins(self):
        road_speed = 3 + (self.elapsed // 10) * 0.8
        for coin in self.coins[:]:
            if not coin:
                continue
            coin.y -= road_speed * time.dt
            coin.rotation_z += 80 * time.dt
            if coin.y < -6:
                self.coins.remove(coin)
                if coin in self.gameplay_elements:
                    self.gameplay_elements.remove(coin)
                destroy(coin)
            elif coin in self.coins:
                dx = abs(self.car.x - coin.x)
                dy = abs(self.car.y - coin.y)
                if dx < 0.5 and dy < 0.5:
                    self.coin_score += 1
                    self.coin_text.text = f"Coins: {self.coin_score}"
                    self.coins.remove(coin)
                    if coin in self.gameplay_elements:
                        self.gameplay_elements.remove(coin)
                    destroy(coin)

    def updategame(self):
        if not self.game_active:
            return
        self.elapsed += time.dt
        self.score = int(self.elapsed)
        self.score_text.text = f"Score: {self.score + self.coin_score * 10}"
        self.control_car()
        self.move_roads()
        self.move_enemies()
        self.move_coins()


app = Ursina(fullscreen=True, title="Maroon Race")

home_page     = HomePage()
settings_page = SettingPage()
gameplay      = GamePlay()

settings_page.enabled = False
gameplay.enabled      = False


def update():
    if gameplay.enabled:
        gameplay.updategame()

def input(key):
    if key == 'escape':
        if gameplay.enabled and gameplay.game_active:
            gameplay.go_to_menu()
        else:
            application.quit()

app.run()
