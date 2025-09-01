import json
import sys
import pygame
import pygame_textinput as ti
from pathlib import Path

Score = 0

pygame.init()

# Fonts
font_large = pygame.font.SysFont("Arial", 36)
font_medium = pygame.font.SysFont("Arial", 28)  # fixed spelling
font_small = pygame.font.SysFont("Arial", 22)

# window varables
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("High Scores")
clock = pygame.time.Clock()

# Text input
name_input = ti.TextInputVisualizer(font_object=font_medium)
name_rect  = pygame.Rect(20, 60, 360, 40)
focused = "name"
status_msg = ""

#Loads the data for the HighScoreData json file
def load_scores(path="HighScoreData.json"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

#sorts the data into a list for the learderboard
def sorted_leaderboard(data):
    return sorted(
        [{"Name": d.get("Name", ""), "Score": d.get("Score", 0)} for d in data],
        key=lambda r: r["Score"],
        reverse=True
    )

#Findes the highest score
def highest_score(data):
    #return max([safe_int(item.get("Score", 0)) for item in data], default=0)
    return max([item.get("Score", 0) for item in data], default=0)

#Saves the users score to the HighScoreData json file the program ends after the score is saved
def save_score(name, path="HighScoreData.json"):
    data = load_scores(path)
    data.append({"Name": name, "Score": Score})
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    pygame.quit()

#Button class
class Button:
    def __init__(self, x, y, w, h, text, onclick, one_press=False):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.onclick = onclick  # <- must be a callable, not the result of a call
        self.one_press = one_press
        self._pressed_last = False
        self.fill = {"normal": (240,240,240), "hover": (200,200,200), "pressed": (160,160,160)}
        self.surface = pygame.Surface(self.rect.size)
        self.text_surf = font_large.render(self.text, True, (30, 30, 30))
        self.text_pos = (
            self.rect.width // 2 - self.text_surf.get_width() // 2,
            self.rect.height // 2 - self.text_surf.get_height() // 2,
        )

    #Sets the display text
    def set_text(self, text):
        self.text = text
        self.text_surf = font_large.render(self.text, True, (30, 30, 30))
        self.text_pos = (
            self.rect.width // 2 - self.text_surf.get_width() // 2,
            self.rect.height // 2 - self.text_surf.get_height() // 2,
        )

    #Detects the users clicks
    def process(self, surface):
        mouse = pygame.mouse.get_pos()
        pressed = pygame.mouse.get_pressed(num_buttons=3)[0]
        state = "normal"

        if self.rect.collidepoint(mouse):
            state = "hover"
            if pressed:
                state = "pressed"
                if self.onclick:
                    if self.one_press or not self._pressed_last:
                        self.onclick()
                        self._pressed_last = True
            else:
                self._pressed_last = False
        else:
            self._pressed_last = False

        self.surface.fill(self.fill[state])
        self.surface.blit(self.text_surf, self.text_pos)
        surface.blit(self.surface, self.rect)

# Create save button
save_btn = Button(
    400, 58, 220, 40,
    "Save Score",
    onclick=lambda: save_score(name_input.value)
)

#Load the scores to be used
scores = load_scores()

#Create the menu
def drawMenu(surface, events):
    global focused, status_msg, scores

    for e in events:
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if name_rect.collidepoint(e.pos):
                focused = "name"

    #Text input box
    name_input.update(events)
    pygame.draw.rect(surface, (70, 70, 70), name_rect, border_radius=8)
    pygame.draw.rect(surface, (140, 140, 140), name_rect, width=2, border_radius=8)
    if focused:
        pygame.draw.rect(surface, (200, 220, 255), name_rect, width=3, border_radius=8)
    surface.blit(font_small.render("Enter Your Name:", True, (230, 230, 230)), (name_rect.x, name_rect.y - 24))
    surface.blit(name_input.surface, (name_rect.x + 8, name_rect.y + (name_rect.height - name_input.surface.get_height()) // 2))

    #Draw the button
    save_btn.process(surface)

    #Desplay the highest score
    surface.blit(font_small.render(status_msg, True, (200, 230, 210)), (20, 290))
    surface.blit(font_small.render(f"Highest Score: {max([item.get("Score", 0) for item in scores], default=0)}", True, (220, 220, 250)), (20, 120))

    #Draw leaderboard
    panel = pygame.Rect(20, 160, 760, 420)
    pygame.draw.rect(surface, (40, 40, 40), panel, border_radius=12)
    pygame.draw.rect(surface, (100, 100, 120), panel, width=2, border_radius=12)
    title = font_medium.render("Leaderboard", True, (230, 230, 250))
    surface.blit(title, (32, 170))
    surface.blit(font_small.render("Name", True, (210, 210, 210)), (36, 208))
    surface.blit(font_small.render("Score", True, (210, 210, 210)), (680, 208))
    pygame.draw.line(surface, (90, 90, 110), (20 + 12, 232), (168, 232), 1)

    #Rows in the leaderboard
    for i, row in enumerate(sorted_leaderboard(scores)[:12], start=1):
        surface.blit(font_small.render(str(row["Name"]), True, (235, 235, 235)), (36, 242 + (i - 1) * 26))
        surface.blit(font_small.render(str(row["Score"]), True, (235, 235, 235)), (680, 242 + (i - 1) * 26))