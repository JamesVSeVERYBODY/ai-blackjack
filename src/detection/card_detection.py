import cv2
import os
import datetime
import time 

cards = [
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
]

cardsIndex = 0

def NamaFile(card_name, card_index):
    x = datetime.datetime.now()
    s = x.strftime(f'%Y-%m-%d-%H%M%S-{card_name}-{card_index}')
    return s

def contours(points):
    area = cv2.contourArea(points)
    return area

def CreateDir(path):
    ls = []
    head_tail = os.path.split(path)
    ls.append(path)
    while len(head_tail[1]) > 0:
        head_tail = os.path.split(path)
        path = head_tail[0]
        ls.append(path)
        head_tail = os.path.split(path)
    for i in range(len(ls) - 2, -1, -1):
        sf = ls[i]
        isExist = os.path.exists(sf)
        if not isExist:
            os.makedirs(sf)

def update_card_index(current_index, total_cards):
    return (current_index + 1) % total_cards

def CreateDataSet(sDirektoriData, sKelas, NoKamera, FrameRate):
    global cards, cardsIndex

    cap = cv2.VideoCapture(NoKamera)
    TimeStart = time.time()
    saveTimeLimit = time.time()
    isSaving = False

    while cap.isOpened():
        success, frame = cap.read()

        sDirektoriKelas = os.path.join(sDirektoriData, cards[cardsIndex])
        CreateDir(sDirektoriKelas)

        imGray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        imThres = cv2.adaptiveThreshold(imGray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 2)
        cv2.imshow("Threshold", imThres)

        totalLabels, label_ids, values, centroid = cv2.connectedComponentsWithStats(imThres, 4, cv2.CV_32S)
        bigIndex = []

        for i in range(totalLabels):
            hw = values[i, 2:4]
            if (150 < hw[0] < 200 and 200 < hw[1] < 500):
                bigIndex.append(i)

        if bigIndex:
            i = bigIndex[0]
            topLeft = values[i, 0:2]
            bottomRight = values[i, 0:2] + values[i, 2:4]
            frame = cv2.rectangle(frame, tuple(topLeft), tuple(bottomRight), color=(0, 0, 255), thickness=3)

        for i in bigIndex:
            topLeft = values[i, 0:2]
            bottomRight = values[i, 0:2] + values[i, 2:4]
            cardImage = imThres[topLeft[1]:bottomRight[1], topLeft[0]:bottomRight[0]]
            cv2.imshow('Card Image', cardImage)
            break

        TimeNow = time.time()
        if TimeNow - TimeStart > 1 / FrameRate:
            sfFile = sDirektoriKelas + "/" + NamaFile(cards[cardsIndex], cardsIndex)
            if isSaving and len(bigIndex) > 0:
                cv2.imwrite(sfFile + '.jpg', cardImage)
            TimeStart = TimeNow

        # Menempatkan teks kartu di tengah
        text = f"{cardsIndex+1}. {cards[cardsIndex]}"
        text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)[0]
        text_x = (frame.shape[1] - text_size[0]) // 2
        text_y = (frame.shape[0] + text_size[1]) // 2
        cv2.putText(frame, text, (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        cv2.putText(frame, "Next (N)", (frame.shape[1] - 120, frame.shape[0] - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1)
        cv2.putText(frame, "Previous (B)", (frame.shape[1] - 120, frame.shape[0] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1)

        if isSaving:
            text = "recording..."
            text_size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
            text_x = (frame.shape[1] - text_size[0]) // 2
            text_y = (frame.shape[0] + text_size[1]) // 2
            cv2.putText(frame, text, (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
        else:
            saveTimeLimit = time.time()

        cv2.imshow("Detecting Card", frame)

        key = cv2.waitKey(5)

        if key == 32:
            isSaving = not isSaving

        if key == ord('n'):
            cardsIndex = update_card_index(cardsIndex, len(cards))
            isSaving = False
            
        if key == ord('b'):  # 'b' key for the previous card
            cardsIndex = (cardsIndex - 1) % len(cards)
            isSaving = False

        if time.time() - saveTimeLimit >= 5:
            cardsIndex += 1
            isSaving = False

        if key & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

DirektoriDataSet = "dataset/CardDataSet"
CreateDataSet(DirektoriDataSet, "", NoKamera=0, FrameRate=20)