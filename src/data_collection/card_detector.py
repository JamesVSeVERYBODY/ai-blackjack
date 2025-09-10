import cv2
import numpy as np
import copy
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.training.classifier import LoadModel
import pygame
import sys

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

        text_coordinate = top_left + [0, -10]
        draw_text(frame, f'{label_kelas[n]} {"{:.2f}".format(hs[0, n])}', text_coordinate - [95, 0])

    return frame

def draw_buttons(screen, font, hit_button, stand_button):
    pygame.draw.rect(screen, (0, 255, 0), hit_button)
    pygame.draw.rect(screen, (255, 0, 0), stand_button)

    screen.blit(font.render("Hit", True, (0, 0, 0)), (hit_button.x + 20, hit_button.y + 10))
    screen.blit(font.render("Stand", True, (0, 0, 0)), (stand_button.x + 10, stand_button.y + 10))

def handle_buttons(mouse_pos, hit_button, stand_button):
    if hit_button.collidepoint(mouse_pos):
        print("Hit button clicked")
        # Tambahkan logika yang sesuai untuk "Hit" di sini

    if stand_button.collidepoint(mouse_pos):
        print("Stand button clicked")
        # Tambahkan logika yang sesuai untuk "Stand" di sini

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera")
        exit()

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

    model = LoadModel("models/Bobot.h5")

    pygame.init()
    clock = pygame.time.Clock()

    screen_width, screen_height = 700, 700
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Blackjack Game")

    font = pygame.font.Font(None, 36)

    # Ganti posisi tombol "Hit" dan "Stand"
    hit_button = pygame.Rect(screen_width // 4 - 50, screen_height - 100, 100, 50)
    stand_button = pygame.Rect(screen_width // 4 * 3 - 50, screen_height - 100, 100, 50)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading frame")
            break
    
        imThres = preprocess_image(frame)
        frame = process_card(imThres, model, label_kelas)
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
    
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                handle_buttons(mouse_pos, hit_button, stand_button)
    
        draw_buttons(screen, font, hit_button, stand_button)
    
        # Flip gambar secara horizontal untuk mengatasi efek mirror
        frame = cv2.flip(frame, 1)
    
        # Konversi dari format OpenCV (BGR) ke format Pygame (RGB)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame = np.rot90(frame)
    
        # Konversi array NumPy ke objek Surface Pygame
        frame_surface = pygame.surfarray.make_surface(frame)
    
        # Tampilkan gambar dari kamera di jendela Pygame
        screen.blit(frame_surface, (0, 0))
    
        pygame.display.flip()
        clock.tick(60)
    
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()