"""Luxury vanilla-coffee room scent, vanilla added last."""
import os
TEXT = (
    "Vanilla-Coffee Room Scent (room only, never on skin)\n"
    "Simmer 500 ml water with 2 tbsp lightly cracked coffee beans, 1 cinnamon stick, "
    "2 wide orange-peel strips, 1 clove and a pinch of salt for 10 minutes on the lowest "
    "heat; do not boil. Off the heat, stir in 1 tsp vanilla extract and 1 tsp brown sugar, "
    "cover and steep 20 minutes - vanilla added last stays soft, not sharp. Strain, cool, "
    "bottle and refrigerate up to 3 days; shake and mist the air or curtains (test fabric "
    "first). It smells like a quiet hotel lobby: warm vanilla first, roasted coffee "
    "underneath, orange lifting the edges, cinnamon barely a whisper."
)
assert 1 <= len(TEXT) <= 800 and "room only" in TEXT
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
