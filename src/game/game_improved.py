import cv2
import numpy as np
import copy
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.training.classifier import LoadModel
import pygame
import sys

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

        card = label_kelas[n]

        text_coordinate = top_left + [0, -10]
        draw_text(frame, f'{label_kelas[n]} {"{:.2f}".format(hs[0, n])}', text_coordinate - [95, 0])

    return frame, card

def draw_buttons(screen, font, hit_button, stand_button,info_box1,start_button, bet1_button, bet2_button, game_state):
    if game_state == 0:
        pygame.draw.rect(screen, (255, 0, 0), bet1_button)
        screen.blit(font.render("Bet $100", True, (0, 0, 0)), (bet1_button.x + 10, bet1_button.y + 10))
        
        pygame.draw.rect(screen, (255, 0, 0), bet2_button)
        screen.blit(font.render("Bet $1000", True, (0, 0, 0)), (bet2_button.x + 15, bet2_button.y + 10))
        
    if game_state == 5:
        pygame.draw.rect(screen, (10, 255, 255), info_box1)
        screen.blit(font.render("You Win", True, (0, 0, 0)), (info_box1.x + 35, info_box1.y + 30))
    if game_state == 6:
        pygame.draw.rect(screen, (10, 255, 255), info_box1)
        screen.blit(font.render("You Lose", True, (0, 0, 0)), (info_box1.x + 35, info_box1.y + 30))
    if game_state == 3:
        pygame.draw.rect(screen, (255, 0, 0), stand_button)
        screen.blit(font.render("Stand", True, (0, 0, 0)), (stand_button.x + 10, stand_button.y + 10))
    if game_state > 0 and game_state < 5:
        pygame.draw.rect(screen, (0, 255, 0), hit_button)
        screen.blit(font.render("Hit", True, (0, 0, 0)), (hit_button.x + 20, hit_button.y + 10))

    if game_state == 5 or game_state == 6:
        pygame.draw.rect(screen, (0, 0, 255), start_button)
        screen.blit(font.render("Play Again", True, (0, 0, 0)), (start_button.x + 20, start_button.y + 10))

def draw_info_box(screen, font, text_left, text_right, game_state, player_card, dealer_card, money, bet,  card = ""):
    info_box_width = screen.get_width()
    info_box_height = 200  # Ganti tinggi kotak informasi sesuai kebutuhan
    info_box = pygame.Surface((info_box_width, info_box_height), pygame.SRCALPHA)

    # Gambar rectangle dengan sudut melengkung (rounded corner)
    pygame.draw.rect(info_box, (255, 255, 255, 200), (0, 0, info_box_width, info_box_height), border_radius=10)
    pygame.draw.rect(info_box, (0, 0, 0), (0, 0, info_box_width, info_box_height), 2, border_radius=10)

    # Tentukan lebar masing-masing kolom (50% dari lebar kotak informasi)
    column_width = info_box_width // 2

    # Gambar garis pembatas antara dua kolom
    pygame.draw.line(info_box, (0, 0, 0), (column_width, 0), (column_width, info_box_height), 2)

    # Buat dua area teks berdampingan di dalam kotak informasi
    text_surface_left = font.render(text_left + f' : {sum_cards(player_card)}', True, (0, 0, 0))  # Black text

    text = '-'
    if game_state == 5 or game_state == 6:
        text = sum_cards(dealer_card)
    text_surface_right = font.render(text_right + f' : {text}', True, (0, 0, 0))  # Black text

    # Tentukan posisi relatif dari setiap area teks
    text_rect_left = text_surface_left.get_rect(center=(column_width // 2, info_box_height // 2 - 50))
    text_rect_right = text_surface_right.get_rect(center=(column_width + column_width // 2, info_box_height // 2 - 50))

    # Tampilkan area teks di dalam kotak informasi
    info_box.blit(text_surface_left, text_rect_left)
    info_box.blit(text_surface_right, text_rect_right)

    #pygame.draw.rect(info_box, (0, 255, 0, 200), (5, 5, (info_box_width / 4) + 30, 30), border_radius=2)
    info_box.blit(font.render(f'Money = {money}', True, (0, 0, 0)), (5, 170))
    info_box.blit(font.render(f'Bet = {bet}', True, (0, 0, 0)), (info_box_width / 2 + 5, 170))

    i = 0
    for card in player_card:
        c = label_kelas[card]
        info_box.blit(font.render(f'{c}', True, (0, 0, 0)), (10, (info_box_height / 2) - 40  + 20 * i))
        i += 1
        
    i = 0
    for card in dealer_card:
        c = label_kelas[card]
        
        txt = '-'
        if game_state == 5 or game_state == 6:
            txt = c

        info_box.blit(font.render(f'{txt}', True, (0, 0, 0)), (info_box_width / 2 + 10, (info_box_height / 2) - 40  + 20 * i))
        i += 1

    if game_state == 1:
        # Set the size of the green box to 10x10 pixels
        pygame.draw.rect(info_box, (0, 255, 0, 200), (5, 5, (info_box_width / 4) + 30, 30), border_radius=2)
        # Add text to the green box
        info_box.blit(font.render("Drawing Cards", True, (0, 0, 0)), (20, 5))
    elif game_state == 2:
        # Set the size of the green box to 10x10 pixels
        pygame.draw.rect(info_box, (0, 255, 0, 200), (info_box_width / 2 + 5, 5, (info_box_width / 4) + 30, 30), border_radius=2)
        # Add text to the green box
        info_box.blit(font.render("Drawing Cards", True, (0, 0, 0)), (info_box_width / 2 + 20, 5))
    elif game_state == 3:
        # Set the size of the green box to 10x10 pixels
        pygame.draw.rect(info_box, (0, 255, 0, 200), (5, 5, (info_box_width / 4) + 30, 30), border_radius=2)
        # Add text to the green box
        info_box.blit(font.render("Player's Turn", True, (0, 0, 0)), (20, 5))
    elif game_state == 4:
        # Set the size of the green box to 10x10 pixels
        pygame.draw.rect(info_box, (0, 255, 0, 200), (info_box_width / 2 + 5, 5, (info_box_width / 4) + 30, 30), border_radius=2)
        # Add text to the green box
        info_box.blit(font.render("Dealer's Turn", True, (0, 0, 0)), (info_box_width / 2 + 20, 5))

    screen.blit(info_box, (0, screen.get_height() - info_box_height))

def sum_cards(cards):
    sum = 0
    for card in cards:
        c = label_kelas[card].split(' ')[1]
        sum += card_value[c]

    return sum

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera")
        exit()
        
    info_box1 = pygame.Rect(1200 // 4 - 60, 600 - 200, 220, 80)  # Ganti ukuran kotak sesuai kebutuhan
    background_image = pygame.image.load("blackjack.jpg")  # Ganti "blackjack.jpg" dengan nama file gambar yang Anda miliki
    background_rect = background_image.get_rect()
    enlarged_background = pygame.transform.scale(background_image, (700, 700))    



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

    font = pygame.font.Font(None, 30)
    
    info_text_left = "Players Card"
    info_text_right = "Dealers Card"

    # Ganti posisi tombol "Hit" dan "Stand"
    hit_button = pygame.Rect(screen_width // 4 - 50, screen_height - 100, 100, 50)
    stand_button = pygame.Rect(screen_width // 4 * 3 - 50, screen_height - 100, 100, 50)
    start_button = pygame.Rect(screen_width // 4 * 3 - 250, screen_height - 200, 160, 50)
    bet1_button = pygame.Rect(screen_width // 4 * 3 - 230, screen_height - 260, 120, 40)
    bet2_button = pygame.Rect(screen_width // 4 * 3 - 240, screen_height - 190, 140, 40)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading frame")
            break
    
        imThres = preprocess_image(frame)
        frame, detected_card = process_card(imThres, model, label_kelas)

        #####TESTING#####
        detected_card = random.randrange(1, len(label_kelas))
        #################
    
        if detected_card == "Closed Card":
            detected_card = ""

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()

                if game_state == 0 and bet1_button.collidepoint(mouse_pos):
                    bet = 100
                    money -= bet
                    game_state = 1
                if game_state == 0 and bet2_button.collidepoint(mouse_pos):
                    bet = 1000
                    money -= bet
                    game_state = 1

                ## Player's first card
                elif game_state == 1 and detected_card != "" and hit_button.collidepoint(mouse_pos):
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
    
        # Konversi dari format OpenCV (BGR) ke format Pygame (RGB)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = np.rot90(frame)
    
        # Konversi array NumPy ke objek Surface Pygame
        frame_surface = pygame.surfarray.make_surface(frame)
    
        # Tampilkan gambar dari kamera di jendela Pygame
        screen.blit(enlarged_background, background_rect)
        screen.blit(frame_surface, (30, 30))
        draw_buttons(screen, font, hit_button, stand_button,info_box1,start_button, bet1_button, bet2_button, game_state)
        
        draw_info_box(screen, font, info_text_left, info_text_right, game_state, player_card, dealer_card, money, bet, detected_card)  # Include turn_text

        pygame.display.flip()
        clock.tick(80)
        
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()