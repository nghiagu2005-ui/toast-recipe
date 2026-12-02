# Entry program for the Midnight Toast Recipe Contest: writes the
# recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = 'MIDNIGHT MISO-HONEY BUTTER TOAST (1 slice, 4 pantry things: miso, honey, chili flakes, sesame seeds). Mash 1 tsp miso + 1 tsp honey into 1 tbsp soft butter. Toast thick bread dark and crisp. Spread edge to edge while hot so it melts into every pore. Shower with chili flakes and sesame. Eat standing at the counter at 12:04 a.m., straight off the board, while the butter runs to your wrist. Salty, sweet, warm heat, crunch: a whole midnight in four bites. Beginner rule: if the toast is pale, it is not done - take it darker than feels safe.'

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
