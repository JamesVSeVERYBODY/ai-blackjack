import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))
from src.training.classifier import TrainingCNN

DirektoriDataSet = "dataset/CardDataSet"

JumlahEpoh = 15

LabelKelas = (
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

TrainingCNN(JumlahEpoh, DirektoriDataSet, LabelKelas,"models/Bobot.h5")