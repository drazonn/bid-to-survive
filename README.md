# Bid to Survive

**In Class Project Title:** Bid to Survive: A Two Player Island Survival Game

## Student Developer

- **Name:** Göktuğ Turhan
- **Student Number:** 250416020

## Course Info

- **Course Code and Name:** EEM2005 - Programming in Engineering
- **Academic Term:** Fall 2026-2027
- **Instructor:** Assist. Prof. Dr. Ulya Bayram (@ubayram)
- **University:** Çanakkale Onsekiz Mart University
- **Faculty:** Faculty of Engineering
- **Department:** Electrical and Electronics Engineering

## Description

Two players are stranded on an island for 4 nights. Before the nights begin, they bid
against each other for useful items. The right item protects a player from the danger
of the night. The game runs in the terminal and its messages are in Turkish.

## How to Play

1. Run the game with `python bid_to_survive.py` and enter two player names.
2. Each player starts with **100 points**, **3 lives** and **10 TL**.
3. The game randomly chooses the dangers of the 4 nights and shows them.
4. Items are sold one by one. On your turn, type a number to bid or `p` to pass.
   A bid must be higher than the last bid and you must have enough money.
   If there is a bid and a player passes, the last bidder buys the item.
5. Press Enter to start each night:
   - If you have the right item, you win **10 points**.
   - If you do not, you lose **1 life** and **20 points**.
6. A player with 0 lives or 0 points is out of the game.
7. At the end, item points and remaining money are added to the score.
   If both players survive, the higher score wins. If only one survives, that player wins.

| Item | Protects from | Points |
|---|---|---|
| Çadır (tent) | yağmur (rain) | 3 |
| Çakmak (lighter) | soğuk (cold) | 2 |
| Battaniye (blanket) | soğuk (cold) | 2 |
| Olta (fishing rod) | açlık (hunger) | 3 |
| İlk yardım çantası (first aid kit) | yaralanma (injury) | 4 |
| Ütü (iron) | nothing, it is a trap! | -1 |

## Requirements

- Python 3
- No extra libraries are needed. The game only uses `random`, which comes with Python.
