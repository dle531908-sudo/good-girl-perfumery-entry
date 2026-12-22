"""Entrypoint for Good Girl, Inspired: A Kitchen Perfumery Recipe bounty. Writes the chosen entry text to entry.txt and stdout."""

from pathlib import Path
import os

CHOSEN_LINE = "Good Girl, inspired, 30 g: tonka bean 2.0 g, vanilla 1.5 g, cacao 1.0 g, almond 1.0 g, coffee 0.8 g, tuberose 0.7 g, jasmine sambac 0.5 g (7.5 g fragrance oils), perfumer's alcohol 22.5 g. Weigh base notes (tonka, vanilla, cacao) into a dark 50 ml bottle, add almond and coffee, then tuberose and jasmine. Add 17.5 g alcohol, cap, swirl 30 seconds. Macerate 14 days in a cool dark cupboard, swirling daily, then add the last 5.0 g alcohol and rest 2 days. Funnel to a spray bottle and label the date; use within 6 months. Patch test first: dilute 1 drop in 4 drops of alcohol, dab inner forearm, wait 24 hours, and do not use if skin reddens, itches or burns."


def find_output_folder() -> Path:
    override = os.getenv("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    system_dir = Path("/output")
    if system_dir.is_dir():
        return system_dir
    return Path(__file__).resolve().parent / "output"


def write_entry() -> None:
    folder = find_output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CHOSEN_LINE + "\n", encoding="utf-8", newline="\n")
    print(CHOSEN_LINE)


write_entry()
