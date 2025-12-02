import pygame
import random
import time

# --- Pygame Initialization ---
pygame.init()

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
NAVY = (0, 30, 80)
GOLD = (255, 215, 0)
SILVER = (192, 192, 192)
LIGHT_GRAY = (220, 220, 220)
GREEN = (50, 200, 50)
RED = (200, 50, 50)

# Screen dimensions
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("US Space Force Ranks Insignia Quiz")

# Fonts
FONT_LARGE = pygame.font.Font(None, 48)
FONT_MEDIUM = pygame.font.Font(None, 36)
FONT_SMALL = pygame.font.Font(None, 28)

# --- Game Data (Simplified Insignia Descriptions) ---
# NOTE: The insignia drawing functions below will visualize these concepts.
# The 'type' key links to the drawing function.

RANKS_DATA = [
    # ENLISTED (E-1 to E-9) - Use a simplified delta and chevron/stripe pattern
    {"rank": "E-1: Specialist 1 (Spc1)", "insignia": {"type": "enlisted", "stripes": 0, "star": False}},
    {"rank": "E-2: Specialist 2 (Spc2)", "insignia": {"type": "enlisted", "stripes": 1, "star": False}},
    {"rank": "E-3: Specialist 3 (Spc3)", "insignia": {"type": "enlisted", "stripes": 2, "star": False}},
    {"rank": "E-4: Specialist 4 (Spc4)", "insignia": {"type": "enlisted", "stripes": 3, "star": False}},
    {"rank": "E-5: Sergeant (Sgt)", "insignia": {"type": "enlisted", "stripes": 4, "star": False}},
    {"rank": "E-6: Technical Sergeant (TSgt)", "insignia": {"type": "enlisted", "stripes": 5, "star": False}},
    {"rank": "E-7: Master Sergeant (MSgt)", "insignia": {"type": "enlisted", "stripes": 6, "star": False}},
    {"rank": "E-8: Senior Master Sergeant (SMSgt)", "insignia": {"type": "enlisted", "stripes": 7, "star": True}},
    {"rank": "E-9: Chief Master Sergeant (CMSgt)", "insignia": {"type": "enlisted", "stripes": 8, "star": True}},
    
    # OFFICER (O-1 to O-10) - Use standard shapes
    {"rank": "O-1: Second Lieutenant", "insignia": {"type": "officer", "shape": "gold_bar"}},
    {"rank": "O-2: First Lieutenant", "insignia": {"type": "officer", "shape": "silver_bar"}},
    {"rank": "O-3: Captain", "insignia": {"type": "officer", "shape": "double_silver_bar"}},
    {"rank": "O-4: Major", "insignia": {"type": "officer", "shape": "gold_leaf"}},
    {"rank": "O-5: Lieutenant Colonel", "insignia": {"type": "officer", "shape": "silver_leaf"}},
    {"rank": "O-6: Colonel", "insignia": {"type": "officer", "shape": "eagle"}},
    
    # GENERAL OFFICERS (O-7 to O-10)
    {"rank": "O-7: Brigadier General", "insignia": {"type": "general", "stars": 1}},
    {"rank": "O-8: Major General", "insignia": {"type": "general", "stars": 2}},
    {"rank": "O-9: Lieutenant General", "insignia": {"type": "general", "stars": 3}},
    {"rank": "O-10: General", "insignia": {"type": "general", "stars": 4}},
]

# --- Drawing Functions for Insignia (Visual Representation) ---

def draw_star(surface, color, center, size):
    """Draws a simple 5-pointed star."""
    points = []
    # Calculate points for a simple star
    for i in range(5):
        angle = i * 2 * 3.14159 / 5 - 3.14159 / 2 # Start at top
        outer_x = center[0] + size * 1.5 * pygame.math.cos(angle)
        outer_y = center[1] + size * 1.5 * pygame.math.sin(angle)
        points.append((outer_x, outer_y))

        angle += 3.14159 / 5
        inner_x = center[0] + size * pygame.math.cos(angle)
        inner_y = center[1] + size * pygame.math.sin(angle)
        points.append((inner_x, inner_y))
    
    if points:
        pygame.draw.polygon(surface, color, points)

def draw_enlisted_insignia(surface, center_x, center_y, stripes, has_star):
    """Draws a simplified Space Force Enlisted insignia (Delta + Stripes)."""
    box_width = 150
    box_height = 100
    
    # Draw background shield/hexagon shape (simplified)
    pygame.draw.rect(surface, NAVY, (center_x - box_width//2, center_y - box_height//2, box_width, box_height), 0, 5)

    # Draw the central Delta (star)
    delta_points = [
        (center_x, center_y - 20),
        (center_x - 10, center_y + 10),
        (center_x + 10, center_y + 10)
    ]
    pygame.draw.polygon(surface, SILVER, delta_points)

    # Draw the stripes (chevrons) below the delta
    stripe_gap = 10
    stripe_y_start = center_y + 20
    stripe_length = 70
    
    for i in range(stripes):
        y = stripe_y_start + i * stripe_gap
        # Left line of the chevron/stripe
        pygame.draw.line(surface, SILVER, (center_x - stripe_length//2, y), (center_x - 5, y), 2)
        # Right line of the chevron/stripe
        pygame.draw.line(surface, SILVER, (center_x + 5, y), (center_x + stripe_length//2, y), 2)
    
    # Draw the USSF star for E-8 and E-9
    if has_star:
        draw_star(surface, SILVER, (center_x + 30, center_y - 30), 5)


def draw_officer_insignia(surface, center_x, center_y, shape):
    """Draws simplified officer insignia (Bars, Leaves, Eagle)."""
    
    if "bar" in shape:
        color = GOLD if "gold" in shape else SILVER
        bar_width = 40
        bar_height = 15
        
        if shape == "gold_bar" or shape == "silver_bar":
            pygame.draw.rect(surface, color, (center_x - bar_width//2, center_y - bar_height//2, bar_width, bar_height))
        elif shape == "double_silver_bar":
            # Two bars side-by-side
            gap = 10
            pygame.draw.rect(surface, color, (center_x - bar_width - gap//2, center_y - bar_height//2, bar_width, bar_height))
            pygame.draw.rect(surface, color, (center_x + gap//2, center_y - bar_height//2, bar_width, bar_height))

    elif "leaf" in shape:
        color = GOLD if "gold" in shape else SILVER
        # Simplified oval/leaf shape
        pygame.draw.ellipse(surface, color, (center_x - 30, center_y - 40, 60, 80))
        
    elif shape == "eagle":
        # Simplified Eagle (large silver circle with wings)
        pygame.draw.circle(surface, SILVER, (center_x, center_y), 30)
        # Simplified wings (lines)
        pygame.draw.line(surface, SILVER, (center_x - 60, center_y - 10), (center_x + 60, center_y - 10), 3)


def draw_general_insignia(surface, center_x, center_y, stars):
    """Draws stars for General Officers."""
    star_size = 10
    star_colors = [SILVER] * stars
    
    if stars == 1:
        positions = [(center_x, center_y)]
    elif stars == 2:
        positions = [(center_x - 20, center_y), (center_x + 20, center_y)]
    elif stars == 3:
        positions = [(center_x - 30, center_y), (center_x, center_y), (center_x + 30, center_y)]
    elif stars == 4:
        positions = [(center_x - 45, center_y), (center_x - 15, center_y), (center_x + 15, center_y), (center_x + 45, center_y)]
        
    for i, pos in enumerate(positions):
        draw_star(surface, star_colors[i], pos, star_size)


def draw_insignia(rank_data, x, y):
    """Router function to draw the correct insignia type."""
    insignia = rank_data['insignia']
    
    if insignia['type'] == 'enlisted':
        draw_enlisted_insignia(screen, x, y, insignia['stripes'], insignia['star'])
    elif insignia['type'] == 'officer':
        draw_officer_insignia(screen, x, y, insignia['shape'])
    elif insignia['type'] == 'general':
        draw_general_insignia(screen, x, y, insignia['stars'])


# --- Game Logic ---

class QuizGame:
    def __init__(self):
        self.score = 0
        self.total_questions = 0
        self.question_index = 0
        self.game_state = "TITLE" # TITLE, QUIZ, RESULT
        self.quiz_list = self.generate_quiz_list()
        self.current_question = None
        self.user_choice = None
        self.message = ""
        self.message_timer = 0
        self.start_new_question()

    def generate_quiz_list(self):
        """Randomize the list of questions for the quiz."""
        quiz = list(RANKS_DATA)
        random.shuffle(quiz)
        self.total_questions = len(quiz)
        return quiz

    def start_new_question(self):
        """Sets up the next question."""
        if self.question_index < len(self.quiz_list):
            correct_rank_data = self.quiz_list[self.question_index]
            correct_rank = correct_rank_data['rank']
            
            # Select 3 incorrect options from other ranks
            all_ranks = [r['rank'] for r in RANKS_DATA]
            incorrect_options = random.sample([r for r in all_ranks if r != correct_rank], 3)
            
            # Combine and shuffle
            options = incorrect_options + [correct_rank]
            random.shuffle(options)
            
            self.current_question = {
                "data": correct_rank_data,
                "options": options,
                "correct_answer": correct_rank
            }
            self.user_choice = None
        else:
            self.game_state = "RESULT"

    def handle_answer(self, choice_index):
        """Processes the user's selected answer."""
        if self.user_choice is None and self.current_question:
            self.user_choice = self.current_question['options'][choice_index]
            correct = (self.user_choice == self.current_question['correct_answer'])
            
            if correct:
                self.score += 1
                self.message = "CORRECT! Oorah!"
                self.message_color = GREEN
            else:
                correct_rank = self.current_question['correct_answer']
                self.message = f"INCORRECT. It was {correct_rank}."
                self.message_color = RED
            
            self.message_timer = time.time()
            self.question_index += 1
            
            # Wait a moment before moving to the next question
            pygame.time.set_timer(pygame.USEREVENT, 1500, 1) # Set a 1.5 second delay

    def reset_game(self):
        """Resets all game parameters for a new round."""
        self.score = 0
        self.question_index = 0
        self.game_state = "TITLE"
        self.quiz_list = self.generate_quiz_list()
        self.current_question = None
        self.user_choice = None
        self.message = ""
        self.message_timer = 0
        self.start_new_question()

    # --- Drawing Methods ---

    def draw_title_screen(self):
        screen.fill(NAVY)
        title = FONT_LARGE.render("US Space Force Ranks Quiz", True, WHITE)
        subtitle = FONT_MEDIUM.render("Identify the Rank Insignia (E-1 to O-10)", True, SILVER)
        start_text = FONT_MEDIUM.render("Press SPACE to Begin", True, GOLD)

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, HEIGHT // 3))
        screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, HEIGHT // 3 + 50))
        screen.blit(start_text, (WIDTH // 2 - start_text.get_width() // 2, HEIGHT * 2 // 3))

    def draw_quiz_screen(self):
        screen.fill(LIGHT_GRAY)
        
        # Header
        question_count_text = FONT_SMALL.render(f"Question {self.question_index} of {self.total_questions}", True, NAVY)
        score_text = FONT_SMALL.render(f"Score: {self.score}", True, NAVY)
        screen.blit(question_count_text, (20, 20))
        screen.blit(score_text, (WIDTH - score_text.get_width() - 20, 20))
        
        # Insignia Drawing Area
        if self.current_question:
            insignia_text = FONT_MEDIUM.render("What Rank Is This?", True, BLACK)
            screen.blit(insignia_text, (WIDTH // 2 - insignia_text.get_width() // 2, 70))
            
            # Draw the insignia in the center
            draw_insignia(self.current_question['data'], WIDTH // 2, 220)
            
            # Options Area
            option_y = 350
            option_height = 50
            option_width = 300
            
            for i, option in enumerate(self.current_question['options']):
                button_rect = pygame.Rect(WIDTH // 2 - option_width // 2, option_y + i * (option_height + 10), option_width, option_height)
                
                button_color = NAVY
                text_color = WHITE
                
                # Check for feedback state
                if self.user_choice is not None:
                    if option == self.current_question['correct_answer']:
                        button_color = GREEN # Correct answer is green
                    elif option == self.user_choice:
                        button_color = RED # Incorrect user choice is red
                    else:
                        button_color = NAVY # Other incorrect options remain navy
                
                pygame.draw.rect(screen, button_color, button_rect, 0, 8) # Draw button
                pygame.draw.rect(screen, BLACK, button_rect, 2, 8) # Draw border
                
                option_text = FONT_SMALL.render(f"{i+1}. {option}", True, text_color)
                screen.blit(option_text, (button_rect.centerx - option_text.get_width() // 2, button_rect.centery - option_text.get_height() // 2))

            # Message feedback
            if self.message:
                message_surf = FONT_MEDIUM.render(self.message, True, self.message_color)
                screen.blit(message_surf, (WIDTH // 2 - message_surf.get_width() // 2, 550))


    def draw_result_screen(self):
        screen.fill(NAVY)
        final_score = FONT_LARGE.render("Quiz Complete!", True, GOLD)
        score_text = FONT_MEDIUM.render(f"You correctly identified {self.score} out of {self.total_questions} ranks.", True, WHITE)
        percentage = round((self.score / self.total_questions) * 100) if self.total_questions > 0 else 0
        percent_text = FONT_MEDIUM.render(f"({percentage}%)", True, SILVER)
        restart_text = FONT_MEDIUM.render("Press SPACE to Play Again", True, LIGHT_GRAY)

        screen.blit(final_score, (WIDTH // 2 - final_score.get_width() // 2, HEIGHT // 3))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 3 + 60))
        screen.blit(percent_text, (WIDTH // 2 - percent_text.get_width() // 2, HEIGHT // 3 + 100))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT * 2 // 3))

# --- Main Game Loop ---

def main():
    game = QuizGame()
    running = True
    clock = pygame.time.Clock()

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN and game.game_state == "QUIZ" and game.user_choice is None:
                mouse_pos = event.pos
                option_y = 350
                option_height = 50
                option_width = 300
                
                # Check which button was clicked
                for i in range(4):
                    button_rect = pygame.Rect(WIDTH // 2 - option_width // 2, option_y + i * (option_height + 10), option_width, option_height)
                    if button_rect.collidepoint(mouse_pos):
                        game.handle_answer(i)
                        break
            
            if event.type == pygame.KEYDOWN:
                if game.game_state == "TITLE" and event.key == pygame.K_SPACE:
                    game.game_state = "QUIZ"
                elif game.game_state == "RESULT" and event.key == pygame.K_SPACE:
                    game.reset_game()
                elif game.game_state == "QUIZ" and game.user_choice is None:
                    # Allow keyboard shortcuts for answers 1-4
                    if event.key == pygame.K_1 or event.key == pygame.K_KP1:
                        game.handle_answer(0)
                    elif event.key == pygame.K_2 or event.key == pygame.K_KP2:
                        game.handle_answer(1)
                    elif event.key == pygame.K_3 or event.key == pygame.K_KP3:
                        game.handle_answer(2)
                    elif event.key == pygame.K_4 or event.key == pygame.K_KP4:
                        game.handle_answer(3)

            # Custom event triggered after a correct/incorrect message delay
            if event.type == pygame.USEREVENT:
                game.message = ""
                game.start_new_question()
                pygame.time.set_timer(pygame.USEREVENT, 0) # Stop the timer


        # --- Draw based on Game State ---
        if game.game_state == "TITLE":
            game.draw_title_screen()
        elif game.game_state == "QUIZ":
            game.draw_quiz_screen()
        elif game.game_state == "RESULT":
            game.draw_result_screen()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()