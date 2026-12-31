from memory_match.core.card import Card, CardState

card = Card(5)

print("Initial state:", card.state)

card.reveal()
print("After reveal:", card.state)

card.hide()
print("After hide:", card.state)

card.reveal()
card.match()
print("After match:", card.state)

assert card.state == CardState.MATCHED

print("Card test completed!")