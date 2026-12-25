class Card:

    # Váriáveis de classe

    suit_names = [
        'Paus',
        'Ouros',
        'Copas',
        'Espadas'
    ]

    rank_names = [
        None, 'Ás', '2', '3', '4', '5',
        '6', '7', '8', '9', '10',
        'Valete', 'Dama', 'Rei', 'Ás'
    ]

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    # Método especial
    def __str__(self):
        return (
            f'{Card.rank_names[self.rank]} '
            f'de {Card.suit_names[self.suit]}'
        )

    # Método especial
    def __lt__(self, other):
        return (self.suit, self.rank) < (
            other.suit, other.rank
        )


import random


class Deck:

    def __init__(self, cards):
        self.cards = cards

    @staticmethod
    def make_cards():

        cards = []

        for suit in range(4):
            for rank in range(2, 15):
                cards.append(Card(suit, rank))

        return cards

    def take_card(self):
        return self.cards.pop()

    def put_card(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)

    def sort(self):
        self.cards.sort()

    def __len__(self):
        return len(self.cards)

cartas = Deck.make_cards()

baralho = Deck(cartas)

print(len(baralho))

""" Criando uma Classe Hand com Herança """

class Hand(Deck):

    def __init__(self, jogador=''):
        self.jogador = jogador
        self.cards = []

#--------------------------------------

hand = Hand('Junior')

carta = baralho.take_card()

hand.put_card(carta)

print(len(hand))

for card in hand.cards:
    print(card)


