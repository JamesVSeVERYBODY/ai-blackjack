import cv2
import numpy as np
import copy
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.training.classifier import LoadModel
import pygame
import sys
import pygame.mixer
import random


label_kelas =(
    "Closed Card",
    "Clubs Two",
    "Clubs Three",
    "Clubs Four",
    "Clubs Five",
    "Clubs Six",
    "Clubs Seven",
    "Clubs Eight",
    "Clubs Nine",
    "Clubs Ten",
    "Clubs Jack",
    "Clubs Queen",
    "Clubs King",
    "Clubs Ace",
    "Hearts Two",
    "Hearts Three",
    "Hearts Four",
    "Hearts Five",
    "Hearts Six",
    "Hearts Seven",
    "Hearts Eight",
    "Hearts Nine",
    "Hearts Ten",
    "Hearts Jack",
    "Hearts Queen",
    "Hearts King",
    "Hearts Ace",
    "Diamonds Two",
    "Diamonds Three",
    "Diamonds Four",
    "Diamonds Five",
    "Diamonds Six",
    "Diamonds Seven",
    "Diamonds Eight",
    "Diamonds Nine",
    "Diamonds Ten",
    "Diamonds Jack",
    "Diamonds Queen",
    "Diamonds King",
    "Diamonds Ace",
    "Spades Two",
    "Spades Three",
    "Spades Four",
    "Spades Five",
    "Spades Six",
    "Spades Seven",
    "Spades Eight",
    "Spades Nine",
    "Spades Ten",
    "Spades Jack",
    "Spades Queen",
    "Spades King",
    "Spades Ace",
    )

card_value = {
    "Two" : 2,
    "Three" : 3,
    "Four" : 4,
    "Five" : 5,
    "Six" : 6,
    "Seven" : 7,
    "Eight" : 8,
    "Nine" : 9,
    "Ten" : 10,
    "Jack" : 10,
    "Queen" : 10,
    "King" : 10,
    "Ace" : 11,
}

def draw_text(img, sText, pos):
    font            = cv2.FONT_HERSHEY_SIMPLEX
    posf            = pos
    fontScale       = 0.7
    fontColor       = (0, 0, 0)
    thickness       = 2
    lineType        = 2
    cv2.putText(img,sText, 
    posf, 
    font, 
    fontScale,
    fontColor,
    thickness,
    lineType)
    return copy.deepcopy(img)

def preprocess_image(image):
    imGray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    imThres = cv2.adaptiveThreshold(imGray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 2)
    return imThres

def process_card(frame, model, label_kelas):
    total_labels, label_ids, values, centroid = cv2.connectedComponentsWithStats(frame, 4, cv2.CV_32S)
  
    card = ""

    big_index = []
    for i in range(total_labels):
        hw = values[i, 2:4]
        if 150 < hw[0] < 200 and 200 < hw[1] < 500:
            big_index.append(i)

    if big_index:
        i = big_index[0]
        top_left = values[i, 0:2]
        bottom_right = values[i, 0:2] + values[i, 2:4]
        frame = cv2.rectangle(frame, tuple(top_left), tuple(bottom_right), color=(0, 0, 255), thickness=3)

    for i in big_index:
        top_left = values[i, 0:2]
        bottom_right = values[i, 0:2] + values[i, 2:4]
        card_image = frame[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]]
        #cv2.imshow('Hasil dari cardImage', card_image)

        card_image = cv2.cvtColor(card_image, cv2.COLOR_GRAY2BGR)

        X = []
        img = cv2.resize(card_image, (128, 128))
        img = np.asarray(img) / 255
        img = img.astype('float32')
        X.append(img)
        X = np.array(X)
        X = X.astype('float32')

        hs = model.predict(X, verbose=0)
        n = np.argmax(hs)

        card = n

        text_coordinate = top_left + [0, -10]
        draw_text(frame, f'{label_kelas[n]} {"{:.2f}".format(hs[0, n])}', text_coordinate - [95, 0])

    return frame, card

def draw_modern_button(screen, rect, text, color, hover_color, is_hovered=False):
    """Draw a modern button with gradient and rounded corners"""
    button_color = hover_color if is_hovered else color
    
    # Draw button with rounded corners
    pygame.draw.rect(screen, button_color, rect, border_radius=15)
    
    # Add subtle border
    pygame.draw.rect(screen, (255, 255, 255, 100), rect, 2, border_radius=15)
    
    # Add shadow effect
    shadow_rect = rect.copy()
    shadow_rect.x += 2
    shadow_rect.y += 2
    pygame.draw.rect(screen, (0, 0, 0, 50), shadow_rect, border_radius=15)
    
    # Center text
    font = pygame.font.Font("assets/fonts/font3.otf", 20)
    text_surface = font.render(text, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=rect.center)
    screen.blit(text_surface, text_rect)

def draw_buttons(screen, font, hit_button, stand_button, info_box1, start_button, bet1_button, bet2_button, game_state):
    mouse_pos = pygame.mouse.get_pos()
    
    if game_state == 0:
        # Bet buttons with modern design
        bet1_hover = bet1_button.collidepoint(mouse_pos)
        bet2_hover = bet2_button.collidepoint(mouse_pos)
        
        draw_modern_button(screen, bet1_button, "Bet $100", (52, 152, 219), (41, 128, 185), bet1_hover)
        draw_modern_button(screen, bet2_button, "Bet $1000", (155, 89, 182), (142, 68, 173), bet2_hover)
        
    if game_state == 5:
        # Win message with celebration colors
        pygame.draw.rect(screen, (46, 204, 113), info_box1, border_radius=20)
        pygame.draw.rect(screen, (255, 255, 255), info_box1, 3, border_radius=20)
        screen.blit(font.render("🎉 YOU WIN! 🎉", True, (255, 255, 255)), (info_box1.x + 40, info_box1.y + 25))
        
    if game_state == 6:
        # Lose message with appropriate colors
        pygame.draw.rect(screen, (231, 76, 60), info_box1, border_radius=20)
        pygame.draw.rect(screen, (255, 255, 255), info_box1, 3, border_radius=20)
        screen.blit(font.render("💔 YOU LOSE 💔", True, (255, 255, 255)), (info_box1.x + 40, info_box1.y + 25))
        
    if game_state == 3:
        # Stand button
        stand_hover = stand_button.collidepoint(mouse_pos)
        draw_modern_button(screen, stand_button, "STAND", (230, 126, 34), (211, 84, 0), stand_hover)
        
    if game_state > 0 and game_state < 5:
        # Hit button
        hit_hover = hit_button.collidepoint(mouse_pos)
        draw_modern_button(screen, hit_button, "HIT", (46, 204, 113), (39, 174, 96), hit_hover)

    if game_state == 5 or game_state == 6:
        # Play again button
        play_hover = start_button.collidepoint(mouse_pos)
        draw_modern_button(screen, start_button, "PLAY AGAIN", (52, 73, 94), (44, 62, 80), play_hover)
    
def draw_info_box(screen, font, text_left, text_right, game_state, player_card, dealer_card, money, bet, card=""):
    info_box_width = screen.get_width()
    info_box_height = 200
    
    # Create modern info box with gradient background
    info_box = pygame.Surface((info_box_width, info_box_height), pygame.SRCALPHA)
    
    # Gradient background
    for y in range(info_box_height):
        alpha = 200 - (y * 50 // info_box_height)
        color = (25, 25, 35, alpha)
        pygame.draw.line(info_box, color, (0, y), (info_box_width, y))
    
    # Add border with rounded corners
    pygame.draw.rect(info_box, (255, 255, 255, 100), (0, 0, info_box_width, info_box_height), 3, border_radius=15)
    
    # Add subtle inner shadow
    pygame.draw.rect(info_box, (0, 0, 0, 30), (2, 2, info_box_width-4, info_box_height-4), border_radius=12)
    
    column_width = info_box_width // 2
    
    # Player section
    player_score = sum_cards(player_card)
    text_surface_left = font.render(f"{text_left}: {player_score}", True, (46, 204, 113))
    text_rect_left = text_surface_left.get_rect(center=(column_width // 2, 30))
    info_box.blit(text_surface_left, text_rect_left)
    
    # Dealer section
    dealer_text = 'Hidden' if game_state < 5 else str(sum_cards(dealer_card))
    text_surface_right = font.render(f"{text_right}: {dealer_text}", True, (231, 76, 60))
    text_rect_right = text_surface_right.get_rect(center=(column_width + column_width // 2, 30))
    info_box.blit(text_surface_right, text_rect_right)

    # Money and bet display with modern styling
    money_text = font.render(f"💰 ${money:,}", True, (241, 196, 15))
    bet_text = font.render(f"🎯 ${bet:,}", True, (155, 89, 182))
    
    info_box.blit(money_text, (20, info_box_height - 40))
    info_box.blit(bet_text, (info_box_width // 2 + 20, info_box_height - 40))

    # Player cards display
    card_y_start = 60
    for i, card in enumerate(player_card):
        card_name = label_kelas[card]
        card_color = (46, 204, 113) if "Hearts" in card_name or "Diamonds" in card_name else (52, 73, 94)
        card_text = font.render(f"🃏 {card_name}", True, card_color)
        info_box.blit(card_text, (20, card_y_start + i * 25))
    
    # Dealer cards display
    for i, card in enumerate(dealer_card):
        card_name = label_kelas[card]
        card_color = (231, 76, 60) if "Hearts" in card_name or "Diamonds" in card_name else (52, 73, 94)
        
        if game_state == 5 or game_state == 6:
            card_text = font.render(f"🃏 {card_name}", True, card_color)
        else:
            card_text = font.render("🃏 Hidden Card", True, (128, 128, 128))

        info_box.blit(card_text, (info_box_width // 2 + 20, card_y_start + i * 25))

    # Game state indicators
    if game_state == 1:
        # Player drawing indicator
        indicator_rect = pygame.Rect(20, 10, 200, 30)
        pygame.draw.rect(info_box, (46, 204, 113, 150), indicator_rect, border_radius=10)
        info_box.blit(font.render("🎮 Player Drawing...", True, (255, 255, 255)), (30, 15))
    elif game_state == 2:
        # Dealer drawing indicator
        indicator_rect = pygame.Rect(info_box_width // 2 + 20, 10, 200, 30)
        pygame.draw.rect(info_box, (231, 76, 60, 150), indicator_rect, border_radius=10)
        info_box.blit(font.render("🤖 Dealer Drawing...", True, (255, 255, 255)), (info_box_width // 2 + 30, 15))
    
    screen.blit(info_box, (0, screen.get_height() - info_box_height))

def sum_cards(cards):
    sum = 0
    for card in cards:
        c = label_kelas[card].split(' ')[1]
        sum += card_value[c]

    return sum

def main():
    pygame.mixer.init()
    pygame.mixer.music.load("assets/audio/hehelmao.mp3")  
    pygame.mixer.music.set_volume(0.8)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera")
        exit()
        
    info_box1 = pygame.Rect(1200 // 4 - 60, 600 - 200, 220, 80)
    background_image = pygame.image.load("assets/images/blackjack.jpg")
    background_rect = background_image.get_rect()
    enlarged_background = pygame.transform.scale(background_image, (700, 700))    

    click_sound = pygame.mixer.Sound("assets/audio/click_sound.wav")
    music_playing = False

    model = LoadModel("models/Bobot.h5")
    
    ## 0 = start, 1 = player drawing, 2 = dealer drawing, 
    ## 3 = player's, 4 = dealer's,
    ## 5 = player win, 6 = player lose
    game_state = 0

    stand = False
    dealer_stand = False

    drawing = 0

    player_card = []
    dealer_card = []

    money = 1000
    bet = 0
    
    pygame.init()
    clock = pygame.time.Clock()

    screen_width, screen_height = 700, 500
    screen = pygame.display.set_mode((screen_width, screen_height + 200))
    pygame.display.set_caption("Blackjack Game")

    font = pygame.font.Font("assets/fonts/font3.otf", 25)
    
    info_text_left = "Players Card"
    info_text_right = "Dealers Card"

    # Modern button layout with better positioning
    button_width, button_height = 120, 50
    button_spacing = 20
    
    # Center the buttons better
    total_buttons_width = button_width * 2 + button_spacing
    start_x = (screen_width - total_buttons_width) // 2
    
    hit_button = pygame.Rect(start_x, screen_height - 120, button_width, button_height)
    stand_button = pygame.Rect(start_x + button_width + button_spacing, screen_height - 120, button_width, button_height)
    
    # Bet buttons - positioned at the bottom
    bet_button_width, bet_button_height = 140, 45
    bet_start_x = (screen_width - bet_button_width * 2 - button_spacing) // 2
    bet1_button = pygame.Rect(bet_start_x, screen_height - 70, bet_button_width, bet_button_height)
    bet2_button = pygame.Rect(bet_start_x + bet_button_width + button_spacing, screen_height - 70, bet_button_width, bet_button_height)
    
    # Play again button - centered
    start_button = pygame.Rect((screen_width - 180) // 2, screen_height - 170, 180, 50)
    
    # Win/Lose message box - centered
    info_box1 = pygame.Rect((screen_width - 300) // 2, screen_height - 220, 300, 80)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading frame")
            break
    
        imThres = preprocess_image(frame)
        frame, detected_card = process_card(imThres, model, label_kelas)

        #####TESTING#####
        #detected_card = random.randrange(1, len(label_kelas))
        #################
    
        if detected_card == 0:
            detected_card = ""

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    if not music_playing:
                        pygame.mixer.music.play(-1)
                        music_playing = True
                    else:
                        pygame.mixer.music.stop()
                        music_playing = False

                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()            

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                click_sound.play()

                if game_state == 0 and bet1_button.collidepoint(mouse_pos):
                    bet = 100
                    money -= bet
                    game_state = 1
                if game_state == 0 and bet2_button.collidepoint(mouse_pos):
                    bet = 1000
                    money -= bet
                    game_state = 1

                ## Player's first card
                elif game_state == 1 and detected_card != "..." and hit_button.collidepoint(mouse_pos):
                    player_card.append(detected_card)
                    drawing += 1

                    if drawing >= 2:
                        game_state = 2
                        drawing = 0

                ## Player's turn
                elif game_state == 3 and detected_card != "" and hit_button.collidepoint(mouse_pos):
                    player_card.append(detected_card)

                    if not dealer_stand:
                        game_state = 4
                
                ## Player stand
                elif game_state == 3 and stand_button.collidepoint(mouse_pos):
                    stand = True
                    game_state = 4

                elif (game_state == 5 or game_state == 6) and start_button.collidepoint(mouse_pos):
                    player_card = []
                    dealer_card = []
                    stand = False
                    dealer_stand = False

                    game_state = 0

        if game_state == 2:
            detected_card = random.randrange(1, len(label_kelas))
        
            dealer_card.append(detected_card)

            drawing += 1

            if drawing >= 2:
                game_state = 3
                drawing = 0
        
        elif game_state == 4:
            detected_card = random.randrange(1, len(label_kelas))
        
            dealer_card.append(detected_card)

            if sum_cards(dealer_card) > 16:
                dealer_stand = True

            if not stand:
                game_state = 3
        

        if game_state < 5:
            if sum_cards(player_card) == 21:
                game_state = 5
            elif sum_cards(dealer_card) == 21:
                game_state = 6
        
        if game_state < 5:
            if sum_cards(player_card) > 21:
                game_state = 6
            elif sum_cards(dealer_card) > 21:
                game_state = 5
        
        if game_state < 5:
            if stand and dealer_stand:
                if sum_cards(player_card) > sum_cards(dealer_card):
                    game_state = 5
                else:
                    game_state = 6
        
        if game_state == 5:
            money += bet * 2
            bet = 0
        elif game_state == 6:
            bet = 0

        # Flip gambar secara horizontal untuk mengatasi efek mirror
        frame = cv2.flip(frame, 1)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = np.rot90(frame)

        frame_surface = pygame.surfarray.make_surface(frame)

        # Create a modern background with overlay
        screen.blit(enlarged_background, background_rect)
        
        # Add a subtle overlay for better text readability
        overlay = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 30))  # Semi-transparent overlay
        screen.blit(overlay, (0, 0))
        
        # Add camera frame with modern border
        frame_border = pygame.Rect(25, 25, frame_surface.get_width() + 10, frame_surface.get_height() + 10)
        pygame.draw.rect(screen, (255, 255, 255, 100), frame_border, border_radius=15)
        pygame.draw.rect(screen, (255, 255, 255, 200), frame_border, 3, border_radius=15)
        screen.blit(frame_surface, (30, 30))
        
        # Add game title
        title_font = pygame.font.Font("assets/fonts/font3.otf", 35)
        title_text = title_font.render("🎰 BLACKJACK AI 🎰", True, (255, 255, 255))
        title_rect = title_text.get_rect(center=(screen_width // 2, 40))
        
        # Add shadow to title
        title_shadow = title_font.render("🎰 BLACKJACK AI 🎰", True, (0, 0, 0))
        title_shadow_rect = title_shadow.get_rect(center=(screen_width // 2 + 2, 42))
        screen.blit(title_shadow, title_shadow_rect)
        screen.blit(title_text, title_rect)
        
        # Add instructions
        instruction_font = pygame.font.Font("assets/fonts/font3.otf", 16)
        if game_state == 0:
            instruction_text = instruction_font.render("Place a card in front of the camera and click a bet amount", True, (255, 255, 255))
        elif game_state == 1:
            instruction_text = instruction_font.render("Click HIT to draw your first cards", True, (255, 255, 255))
        elif game_state == 3:
            instruction_text = instruction_font.render("Click HIT to draw more cards or STAND to end your turn", True, (255, 255, 255))
        else:
            instruction_text = instruction_font.render("", True, (255, 255, 255))
        
        instruction_rect = instruction_text.get_rect(center=(screen_width // 2, screen_height - 30))
        screen.blit(instruction_text, instruction_rect)
        
        draw_buttons(screen, font, hit_button, stand_button, info_box1, start_button, bet1_button, bet2_button, game_state)
        draw_info_box(screen, font, info_text_left, info_text_right, game_state, player_card, dealer_card, money, bet, str(detected_card))

        pygame.display.flip()
        clock.tick(80)
        
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()