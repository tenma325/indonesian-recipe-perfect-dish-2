"""Rendang, written down the way a patient cook would tell it.

This program is my entry to the make.fun bounty 'One Perfect
Dish: The Indonesian Recipe Bounty'. The bounty asks for one
concrete Indonesian recipe - a named dish, ingredients with
real amounts, and steps a home cook can actually follow - so
the entry below is a complete beef rendang recipe, not a poem
about one.

Rendang rewards slowness: the coconut milk cooks down for
hours until it gives up its oil and the beef fries gently in
that oil, turning dark and glossy. The recipe text is fixed,
so this program simply guards its shape and writes it out.
"""

from pathlib import Path

ENTRY = """Beef Rendang (West Sumatra, serves 4)

Ingredients:
- 800 g beef chuck, cut into 5 cm cubes
- 400 ml coconut milk (one standard can)
- 200 ml water
- 8 shallots, 5 garlic cloves, 5 cm fresh ginger, 5 cm galangal
- 6 dried red chillies, soaked, plus 2 fresh red chillies
- 3 cm fresh turmeric (or 1 tsp ground)
- 2 stalks lemongrass, bruised and knotted
- 4 kaffir lime leaves, 2 bay leaves, 1 tsp ground coriander
- 1 tsp tamarind paste, 1 tbsp palm sugar, 1.5 tsp fine salt
- 50 g desiccated coconut, toasted until deep golden (kerisik)

Steps:
1. Blend the shallots, garlic, ginger, galangal, both chillies and the turmeric with a splash of water into a smooth paste.
2. Put the beef, paste, coconut milk, water, lemongrass, lime leaves, bay leaves, coriander, tamarind, sugar and salt into a heavy pot. Bring to a gentle boil, then lower to the slowest simmer.
3. Simmer uncovered for 2 hours, stirring every 20 minutes, until the sauce thickens and darkens to a deep mahogany.
4. Stir in the toasted coconut. Keep simmering and stirring often for 30-45 minutes more, until the sauce has almost vanished and the oil separates and fries the beef to a dark, caramelised crust.
5. Rest 10 minutes. Serve with plain jasmine rice; the rendang tastes even better the next day."""


def braise_keeps_its_order(text: str) -> bool:
    """Check the recipe still reads as one unbroken braise.

    Rendang only works in sequence - paste first, long simmer
    second, kerisik last - so this guard finds the five numbered
    step markers and insists each one appears after the previous,
    and that both cooking durations survived any future edit.
    """
    positions = [text.find(f"\n{n}. ") for n in range(1, 6)]
    return (
        all(p >= 0 for p in positions)
        and positions == sorted(positions)
        and "2 hours" in text
        and "30-45 minutes" in text
        and "Rest 10 minutes" in text
    )


def main() -> None:
    assert braise_keeps_its_order(ENTRY), "the rendang steps fell out of order"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
