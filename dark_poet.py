import random
from textwrap import fill

class DarkSarcasticPoemGenerator:
    def __init__(self, seed=None, line_width=70):
        self.rnd = random.Random(seed)
        self.line_width = line_width

        # --- Vocab tuned for "dark + sarcastic" tone ---

        self.subjects = [
            "my therapist", "the universe", "the algorithm", "my inbox",
            "this city", "your optimism", "the group chat", "my GPA",
            "the moon", "my last brain cell", "capitalism", "Sunday evening"
        ]

        self.first_person = [
            "I", "we", "apparently I", "against my better judgment I",
            "somehow I", "reluctantly I"
        ]

        self.adjectives_dark = [
            "hollow", "static-filled", "graveyard-flavoured", "pixelated",
            "existential", "doom-soaked", "burnt-out", "beautifully broken",
            "radioactive", "catastrophic"
        ]

        self.adjectives_sarcastic = [
            "inspirational", "mind-blowing", "life-changing", "super healthy",
            "perfectly normal", "very sustainable", "spiritually enlightening",
            "user-friendly", "deeply meaningful"
        ]

        self.nouns = [
            "hope", "sleep schedule", "mental health",
            "attention span", "dreams", "boundaries",
            "future plans", "love life", "to-do list",
            "social battery", "inner child", "study plan"
        ]

        self.verbs_negative = [
            "crumbles", "buffering", "glitches", "dissolves",
            "expires", "uninstalls itself", "lags", "freezes",
            "vanishes", "blue-screens"
        ]

        self.actions = [
            "doomscroll in the dark", "refresh bad news",
            "pretend this is fine", "laugh at the chaos",
            "romanticise burnout", "overthink absolutely everything",
            "save memes instead of myself", "ghost my own feelings",
            "open another tab to escape this one"
        ]

        self.time_phrases = [
            "at 3 a.m.", "on a Monday morning", "between deadlines",
            "during office hours", "while the world is on fire",
            "under fluorescent lights", "in the group project from hell",
            "on your birthday", "during the apocalypse soft launch"
        ]

        self.closers = [
            "but hey, at least the Wi-Fi works.",
            "so yes, this counts as character development.",
            "and still, the calendar asks for more.",
            "but the coffee loyalty card says I’m thriving.",
            "yet the feedback form says: 'could try harder'.",
            "and the moon leaves me on read again.",
            "but the playlist keeps calling it a 'vibe'."
        ]

        # Line templates; each is a small pattern with slots to fill.
        self.templates = [
            "{subj} sends me another {adj_sarc} sign.",
            "{fp} watch my {noun} {verb_neg}.",
            "We {action}, {time}.",
            "This {adj_dark} silence feels {adj_sarc}.",
            "{fp} trade my {noun} for notifications.",
            "{subj} calls this growth. I call it damage control.",
            "Somewhere my {noun} is on airplane mode.",
            "The future arrives, {adj_dark} and slightly late.",
        ]

    # ---- Core generation functions ----

    def _fill_template(self, template: str) -> str:
        """Fill one template with random vocabulary choices."""
        return template.format(
            subj=self.rnd.choice(self.subjects),
            fp=self.rnd.choice(self.first_person),
            adj_dark=self.rnd.choice(self.adjectives_dark),
            adj_sarc=self.rnd.choice(self.adjectives_sarcastic),
            noun=self.rnd.choice(self.nouns),
            verb_neg=self.rnd.choice(self.verbs_negative),
            action=self.rnd.choice(self.actions),
            time=self.rnd.choice(self.time_phrases),
        )

    def generate_line(self) -> str:
        template = self.rnd.choice(self.templates)
        line = self._fill_template(template)
        return fill(line, self.line_width)

    def generate_stanza(self, num_lines: int = 4) -> str:
        return "\n".join(self.generate_line() for _ in range(num_lines))

    def generate_poem(self,
                      num_stanzas: int = 3,
                      lines_per_stanza: int = 4) -> str:
        """
        Stopping criterion:
        - poem always has 'num_stanzas' stanzas
        - each stanza has 'lines_per_stanza' lines
        """
        stanzas = [self.generate_stanza(lines_per_stanza)
                   for _ in range(num_stanzas)]
        return "\n\n".join(stanzas)


if __name__ == "__main__":
    # Example usage: generate and print one poem
    generator = DarkSarcasticPoemGenerator(seed=None)  # set int for reproducibility
    poem = generator.generate_poem(num_stanzas=3, lines_per_stanza=4)
    print(poem)
