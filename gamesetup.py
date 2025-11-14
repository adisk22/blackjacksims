# Game Logic

import random
from collections import Counter
def create_deck(nums_decks=1):
    single_deck = [2,3,4,5,6,7,8,9,10,10,10,10,11] * 4
    return single_deck * nums_decks

def draw_card(deck):
    return deck.pop()


def dealer_play(deck, upcard):
    hand = [upcard, draw_card(deck)]
    while True:
        total = hand_total(hand)

        if total > 21:
            return "bust"
        
        elif total >= 17 and not (total == 17 and 11 in hand):
            return "stand"
        else:
            hand.append(draw_card(deck))

def hand_total(hand):
    total = sum(hand)
    aces = hand.count(11)
    while total > 21 and aces:
        total -= 10
        aces -= 1
    return total

def simulate_dealer_busts(start_card, simulations=100):
    busts = 0
    for _ in range(simulations):
        deck = create_deck()
        deck.remove(start_card)
        random.shuffle(deck)
        if dealer_play(deck, start_card) == "bust":
            busts += 1
    
    return busts / simulations

def simulate_dealer_stands(start_card, simulations=100):
    stand_counts = Counter()
    
    for _ in range(simulations):
        deck = create_deck()
        if start_card in deck:
            deck.remove(start_card)
        random.shuffle(deck)

        hand = [start_card, draw_card(deck)]

        while True:
            total = hand_total(hand)

            if total > 21:
                break
                
            elif total >= 17 and not (total == 17 and 11 in hand):
                stand_counts[total] += 1
                break
            else:
                hand.append(draw_card(deck))

    return stand_counts


'''
 for card in range(2, 12):
    bust_rate = simulate_dealer_busts(card)
    print(f"Dealer starting with {card}: Bust rate = {bust_rate}")
 '''       