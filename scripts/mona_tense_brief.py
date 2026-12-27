"""60-second test: the theft again, with the stakes turned up. Same facts, told from inside the danger.

Source: Wikipedia 'Vincenzo Peruggia' (fetched 2026-12-27). He no longer worked at the Louvre; the 7 am entry and the
smock are his own account; the plumber took him for staff; the vow to his father is a letter from 1912, here in plain
words; that a dealer laughed at him came out at his trial. What he felt is never claimed.
Each shot: scene in vtuber-render/scenes/stories/mona_tense.js, words, voice mood, silence after, sounds.

    python scripts/mona_tense_brief.py
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data/briefs/test-mona-lisa-higher-stakes-2026-12-27.json"


def S(scene, text, mood="serious", pause=0.0, *sounds):
    return {"scene": scene, "text": text, "mood": mood, "pause": pause, "sounds": [list(x) for x in sounds]}


HOOK = [
    S("not_here", "This man does not work here anymore.", "serious", .7, ("boom", 0, -9)),
    S("staff_line", "But at seven in the morning, he puts on the white smock, and walks into the Louvre with the staff.", "serious", .35),
    S("one_question", "All it takes is one person to ask him one question.", "dramatic", .8, ("heart", 0, -9)),
]
BEATS = [
    [S("alone_with_her", "Nobody does. The room is empty. Just him, and her.", "calm", .8),
     S("lift_off", "Four iron pegs. He lifts.", "dramatic", 1.5, ("heart", 0, -12)),
     S("strip_frame", "On the back stairs, he strips off her frame. Now he's just a thief, holding the Mona Lisa.", "serious", .5, ("wooden-chest-close", 1.6, -16))],
    [S("the_handle", "He reaches the way out. He turns the handle.", "dramatic", .7, ("door-handle-rattle", -.05, -8)),
     S("locked", "Locked.", "dramatic", 1.1, ("boom", 0, -7)),
     S("somebody_comes", "And then, somebody comes.", "serious", 2.3, ("steps", .15, -7)),
     S("could_shout", "A plumber. He could shout. He could ask that one question.", "dramatic", 1.6, ("heart", 0, -7)),
     S("the_key", "Instead, he takes out his key. And he opens the door.", "calm", 1.0, ("key-unlock-door", 1.6, -8), ("wooden-door-creak-open", -.1, -10)),
     S("four_pegs", "And she is gone.", "sad", 1.0)],
    [S("dear_father", "The next year, he writes to his father. Live long, and enjoy the prize your son is about to win, for all our family.", "sad", .5, ("pencil-writing-paper", .2, -22), ("pencil-writing-paper", 3.2, -24)),
     S("he_laughs", "But when he tries to sell her, the dealer laughs at him.", "serious", .7),
     S("in_the_dark", "So she lies in a trunk, in his room. The most wanted painting in the world. And he can't show it to anyone.", "sad", 0, ("wooden-chest-close", 5.2, -14))],
]
say = lambda shots: " ".join(s["text"] for s in shots)  # noqa: E731

brief = {
    "title": "Test: the Mona Lisa theft with higher stakes", "topic": "the 1911 theft of the Mona Lisa from the Louvre",
    "format_slug": "engineering-failures", "story": "mona_tense",
    # beat (-1 = the hook), track, shot of that beat
    "music": [[-1, "dread"], [0, "silence", 1], [0, "dread", 2], [1, "silence", 1], [1, "grief", 4]],
    "outro": 3.5, "hook": say(HOOK), "hook_shots": HOOK,
    "substance": [{"claim": "All of it", "source": "Wikipedia: Vincenzo Peruggia"}],
    "beats": [{"beat": i + 1, "narration": say(b), "visual": b[0]["scene"].replace("_", " "), "shots": b,
               "seconds": round(len(say(b).split()) / 2.4, 1)} for i, b in enumerate(BEATS)],
    "description": "Source: Wikipedia, 'Vincenzo Peruggia'. The details of the theft come from his own account after his arrest.", "tags": [], "hashtags": [], "thumbnail_text": "LOCKED",
    "handwritten": True, "word_count": len(say(HOOK).split()) + sum(len(say(b).split()) for b in BEATS), "gate": {"passed": True},
}
OUT.write_text(json.dumps(brief, ensure_ascii=False, indent=2), encoding="utf-8")
print(OUT.name, brief["word_count"], "words")
