"""Hand-written, source-checked brief: the 1911 theft that made the Mona Lisa famous.

Recognition gate 2026-12-26: 'Mona Lisa' 4,359 views/day (floor 2,500). Angle: the thief made her famous.
Facts: Wikipedia 'Vincenzo Peruggia' and 'Mona Lisa' (fetched 2026-12-26). Left out on purpose: the Valfierno
forgery plot (one unreliable source) and the claim that he hid her under his smock (she would not have fitted).
Every shot is (scene in vtuber-render/scenes/stories/mona_lisa.js, the words spoken over it).

    python scripts/mona_lisa_brief.py
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data/briefs/mona-lisa-stolen-by-a-handyman-2026-12-26.json"
WIKI_P, WIKI_M = "Wikipedia: Vincenzo Peruggia", "Wikipedia: Mona Lisa"

HOOK = [
    ("crowd_now", "Every year, around ten million people push into one room in Paris to look at one small painting."),
    ("thirty_seconds", "Most of them get about thirty seconds with her."),
    ("empty_wall", "But in 1911, people came to this museum to stare at an empty wall."),
    ("handyman", "Because a handyman had walked out with her. And the strange part is, he's a big reason you know her name."),
]
BEATS = [
    [("leonardo_studio", "Leonardo da Vinci started painting her around 1503. Oil paint, on a plank of poplar wood."),
     ("king_francis", "After he died, the king of France took her in."),
     ("napoleon_bed", "Later, Napoleon hung her in his bedroom."),
     ("one_of_many", "Art experts adored her. But to ordinary people, she was one old painting among hundreds.")],
    [("peruggia_intro", "Then came Vincenzo Peruggia. A decorator, from a small village in the Italian Alps."),
     ("glass_case", "He moved to Paris, and the Louvre hired him to clean and reframe paintings. He even helped build the case that protected her."),
     ("case_opens", "So he knew exactly how to open it."),
     ("towers_boast", "Was the museum worried? Its director had joked that stealing the Mona Lisa would be like stealing the towers of Notre Dame.")],
    [("calendar_monday", "Monday, the twenty-first of August, 1911. The museum is closed for the day."),
     ("white_smock", "Around seven in the morning, by his own account, Peruggia walks in through the workers' door. He's wearing the same white smock they all wear."),
     ("blend_in", "Nobody looks twice."),
     ("four_pegs", "He waits until the room is empty. Then he lifts her off four iron pegs.")],
    [("staircase", "He slips into a service staircase, and takes off the case and the frame."),
     ("locked_door", "Then he reaches the way out. And the door is locked."),
     ("plumber_key", "A plumber comes along. He sees a white smock, thinks Peruggia works there, and opens the door for him."),
     ("street_paris", "And just like that, the Mona Lisa is out on the streets of Paris.")],
    [("clock_day", "Here's the embarrassing part. Nobody noticed until the next day."),
     ("painter_arrives", "A painter came in to copy her, and found an empty space."),
     ("photographers", "Even then, some people thought she was just away being photographed."),
     ("museum_shut", "When the truth landed, the Louvre shut for a week.")],
    [("sixty_police", "At least sixty policemen searched the building."),
     ("two_three_days", "The man in charge said it would only take two or three days."),
     ("ships_searched", "Everyone on an ocean liner was searched before it could sail. In New York, police searched another ship."),
     ("apollinaire_jail", "They arrested a poet, Guillaume Apollinaire."),
     ("picasso_questioned", "He pointed them to a friend. A young painter called Pablo Picasso."),
     ("both_free", "Both of them were innocent.")],
    [("thumbprint", "Meanwhile, the real thief had left his thumbprint on the glass."),
     ("fingerprint_files", "And his prints were already in the police files, from an earlier arrest. They just forgot to check his name."),
     ("table_detective", "A detective even came to his apartment. He wrote his report leaning on a table. The painting was hidden right underneath it."),
     ("detective_leaves", "He believed Peruggia's story, and he left.")],
    [("newspapers", "And while the police looked the wrong way, something else was happening. Newspapers all over the world were telling her story."),
     ("rewards", "They offered rewards for information."),
     ("songs_films", "There were songs about her. There were films."),
     ("queue_empty", "And when the Louvre opened again, crowds came to stare at the empty space on the wall."),
     ("famous_face", "She was gone. And suddenly, she was everywhere.")],
    [("trunk", "For two years, she sat in a trunk in his apartment."),
     ("letter_father", "He wrote to his father that his fortune would arrive in one shot."),
     ("train_italy", "Then, in 1913, he took her to Italy by train."),
     ("letter_leonardo", "He contacted an art dealer in Florence, and called himself Leonardo.")],
    [("hotel_reveal", "The dealer brought in the director of the Uffizi gallery, who looked closely. It was really her."),
     ("arrest", "They took her away for safekeeping. Then they told the police, who arrested him at his hotel.")],
    [("patriot", "Peruggia said he did it for his country."),
     ("napoleon_grabs", "Napoleon had stolen her from Italy, and he was bringing her home. Except, that never happened."),
     ("leonardo_travels", "Leonardo had carried her to France himself, about two hundred and fifty years before Napoleon was born."),
     ("seven_months", "In the end, he served about seven months.")],
    [("crowd_italy", "In Florence, thirty thousand people rushed to see her."),
     ("home_again", "And in January 1914, she went back on her wall in Paris."),
     ("copied", "From then on, she was copied onto everything. One count found two thousand adverts."),
     ("hundred_million", "By 1962, she was valued at a hundred million dollars."),
     ("bulletproof", "Today she sits behind bulletproof glass, in a case with its own climate.")],
    [("her_view", "So why did people line up to see an empty wall? Because he didn't only take a painting. He gave her a story."),
     ("held_door", "Leonardo made her a masterpiece. But a man in a white smock, and a plumber who held the door, helped make her the most famous face in the world."),
     ("last_look", "And the morning she left, nobody even noticed.")],
]


def say(shots):
    return " ".join(t for _, t in shots)


def listed(shots):
    return [{"scene": s, "text": t} for s, t in shots]


def main():
    words = len(say(HOOK).split()) + sum(len(say(b).split()) for b in BEATS)
    used = [s for b in [HOOK, *BEATS] for s, _ in b]
    assert len(used) == len(set(used)), "a scene is used twice"
    brief = {
        "title": "Nobody Cared About the Mona Lisa Until This Man Stole Her",
        "alt_titles": ["The Handyman Who Made the Mona Lisa Famous", "How a Plumber Helped Steal the Mona Lisa"],
        "topic": "the 1911 theft of the Mona Lisa from the Louvre",
        "format_slug": "engineering-failures",
        "story": "mona_lisa",
        # (beat it starts at, -1 = the hook; track in format-render/assets/music/themes)
        "music": [[-1, "scheming"], [0, "elevator"], [2, "sneaky"], [4, "duck"], [5, "investigations"], [7, "scheming"],
                  [8, "sneaky"], [10, "elevator"], [11, "monkeys"]],
        "outro": 4.5,     # seconds of picture and music after the last word
        "hook": say(HOOK),
        "hook_shots": listed(HOOK),
        "substance": [
            {"claim": "A plumber, thinking he was staff, unlocked the door for Peruggia.", "source": WIKI_P},
            {"claim": "The detective wrote his report leaning on the table the painting was hidden under.", "source": WIKI_P},
            {"claim": "His prints were in police files, but police forgot to add his name to the list to check.", "source": WIKI_P},
            {"claim": "Apollinaire was arrested and Picasso questioned; both were cleared.", "source": WIKI_M},
            {"claim": "In 1911 the painting was still not popular among the lay public.", "source": WIKI_M},
        ],
        "beats": [{"beat": i + 1, "narration": say(b), "visual": b[0][0].replace("_", " "), "shots": listed(b),
                   "seconds": round(len(say(b).split()) / 2.4, 1)} for i, b in enumerate(BEATS)],
        "description": ("On 21 August 1911, a decorator called Vincenzo Peruggia walked out of the Louvre with the Mona Lisa. "
                        "The search, the headlines and the empty wall helped make her the most famous painting in the world.\n\n"
                        "Sources: Wikipedia, 'Vincenzo Peruggia' and 'Mona Lisa', and the sources they cite. "
                        "The details of the theft itself come from Peruggia's own account after his arrest."),
        "tags": ["Mona Lisa", "Mona Lisa theft", "Vincenzo Peruggia", "Louvre", "art heist", "history"],
        "hashtags": ["#monalisa", "#history", "#heist"],
        "thumbnail_text": "HE JUST WALKED OUT",
        "handwritten": True,
        "word_count": words,
        "gate": {"passed": True},
    }
    OUT.write_text(json.dumps(brief, ensure_ascii=False, indent=2), encoding="utf-8")
    print(OUT.name, words, "words,", len(BEATS), "beats,", len(used), "shots")


if __name__ == "__main__":
    main()
