"""Cycles of the myth library. Order here is the order on the library home page.

Each cycle: key, name, blurb, and the myth keys in reading order (the order inside a
cycle follows the story: the list is written by build_myths.py from each myth's `order`
in final.json unless a myth module gives a different position).
"""

CYCLES = [
    ("beginnings", "Beginnings and the First Gods",
     "Chaos, Earth and Sky, the castration of Uranus, the ages of mankind, Prometheus and Pandora."),
    ("rise-of-zeus", "The Rise of Zeus",
     "The birth and hiding of Zeus, the Titanomachy and the war against the Giants."),
    ("olympians", "The Olympians",
     "The twelve gods: their births, contests, gifts, punishments and sacred places."),
    ("demeter", "Demeter and Persephone",
     "The abduction of Persephone and the Mysteries at Eleusis."),
    ("thebes", "The House of Cadmus and Thebes",
     "Cadmus, Oedipus and the Sphinx, the Seven, the Epigoni, Antigone and Pentheus."),
    ("heracles", "Heracles",
     "The birth, madness, twelve labors, wars and death of Heracles."),
    ("athens", "Theseus and Athens",
     "Theseus, the bandits of the Isthmus, the Minotaur, Daedalus and the centaurs."),
    ("perseus", "Perseus and the Early Heroes",
     "Perseus, Bellerophon and the Chimaera, the daughters of Proetus and Idas."),
    ("jason", "Jason and the Argonauts",
     "The Golden Fleece, the voyage of the Argo, and Medea."),
    ("houses", "The Houses of Atreus and Pelops",
     "Pelops, the curse of the house of Atreus, the Calydonian hunt and Alcestis."),
    ("trojan-war", "The Trojan War",
     "From the founding of Troy and the judgement of Paris to the sack of the city."),
    ("returns", "The Returns",
     "The Nostoi and the whole Odyssey, book by book."),
    ("aeneas", "Aeneas",
     "The Aeneid, book by book, from the fall of Troy to Latium."),
    ("love-and-transformation", "Love and Transformation Tales",
     "Tales of love, change and punishment from Ovid and the notes."),
    ("roman-legend", "Roman Legend",
     "Romulus, Numa, Horatius, and the old gods and places of Italy."),
]

CYCLE_KEYS = [c[0] for c in CYCLES]
CYCLE_NAME = {c[0]: c[1] for c in CYCLES}
CYCLE_BLURB = {c[0]: c[2] for c in CYCLES}

# Cycle assignment for every myth entry in final.json. The module files only give the
# cycle name; this map is the single place that decides where a myth lives, so a myth
# cannot be lost between two modules.
MYTH_CYCLE = {
    # beginnings
    "creation-from-chaos": "beginnings", "castration-of-uranus": "beginnings",
    "five-ages": "beginnings", "flood-myth": "beginnings", "prometheus-fire": "beginnings",
    "pandora-created": "beginnings", "io-and-argus": "beginnings",
    # rise of Zeus
    "birth-of-zeus": "rise-of-zeus", "titanomachy": "rise-of-zeus", "gigantomachy": "rise-of-zeus",
    # olympians
    "olympians": "olympians", "birth-of-athena": "olympians", "birth-of-apollo": "olympians",
    "python-delphi": "olympians", "contest-athena-poseidon": "olympians",
    "hermes-cattle": "olympians", "hephaestus-net": "olympians", "panathenaea": "olympians",
    "judgment-of-the-dead": "olympians", "birth-of-dionysus": "olympians", "zagreus": "olympians",
    # demeter
    "abduction-of-persephone": "demeter", "eleusinian-mysteries": "demeter",
    # thebes
    "founding-of-thebes": "thebes", "oedipus-myth": "thebes", "oedipus-sphinx": "thebes",
    "seven-against-thebes": "thebes", "epigoni-myth": "thebes", "antigone-myth": "thebes",
    "pentheus-myth": "thebes",
    # heracles
    "birth-of-heracles": "heracles", "heracles-madness": "heracles", "heracles-omphale": "heracles",
    "heracles-troy": "heracles", "heracles-gigantomachy": "heracles",
    "heracles-twelve-labs": "heracles", "death-of-heracles": "heracles",
    "sea-monster-trojan": "heracles",
    "heracles-first-labor": "heracles", "heracles-second-labor": "heracles",
    "heracles-third-labor": "heracles", "heracles-fourth-labor": "heracles",
    "heracles-fifth-labor": "heracles", "heracles-sixth-labor": "heracles",
    "heracles-seventh-labor": "heracles", "heracles-eighth-labor": "heracles",
    "heracles-ninth-labor": "heracles", "heracles-tenth-labor": "heracles",
    "heracles-eleventh-labor": "heracles", "heracles-twelfth-labor": "heracles",
    # athens
    "theseus-bandits": "athens", "theseus-bull": "athens", "theseus-ariadne": "athens",
    "daedalus-icarus": "athens", "scylla-megara": "athens", "dionysus-ariadne": "athens",
    "centauromachy": "athens",
    # perseus
    "perseus-medusa": "perseus", "perseus-andromeda": "perseus", "bellerophon": "perseus",
    "idas-marpessa": "perseus", "proetides": "perseus",
    # jason
    "jason-iolcus": "jason", "argonauts-voyage": "jason", "golden-fleece": "jason",
    "argonauts-lemnos": "jason", "jason-harpies": "jason", "jason-absyrtus": "jason",
    "medea-peleas": "jason", "medea-corinth": "jason",
    # houses
    "house-of-atreus": "houses", "pelops-myth": "houses", "calydonian-boar-hunt": "houses",
    "death-of-meleager": "houses", "alcestis-myth": "houses",
    # trojan war
    "founding-of-troy": "trojan-war", "paris-oenone": "trojan-war",
    "marriage-peleus-thetis": "trojan-war", "judgment-of-paris": "trojan-war",
    "helen-suitor": "trojan-war", "abduction-of-helen": "trojan-war",
    "achilles-scyros": "trojan-war", "iphigenia-myth": "trojan-war", "trojan-war": "trojan-war",
    "iliad-book-1": "trojan-war", "iliad-book-3": "trojan-war", "iliad-book-5": "trojan-war",
    "iliad-book-6": "trojan-war", "iliad-book-7": "trojan-war", "iliad-book-9": "trojan-war",
    "iliad-book-14": "trojan-war", "iliad-book-16": "trojan-war", "iliad-book-18": "trojan-war",
    "iliad-book-22": "trojan-war", "iliad-book-24": "trojan-war",
    "death-of-hector": "trojan-war", "death-of-achilles": "trojan-war",
    "wooden-horse": "trojan-war", "sack-of-troy": "trojan-war",
    # returns
    "returns": "returns", "cattle-of-helius": "returns", "odysseus-penelope": "returns",
    # aeneas
    "aeneid-book-1": "aeneas", "aeneid-book-2": "aeneas", "aeneid-book-3": "aeneas",
    "aeneid-book-4": "aeneas", "aeneid-book-5": "aeneas", "aeneid-book-6": "aeneas",
    "aeneid-book-7": "aeneas", "aeneid-book-8": "aeneas", "aeneid-book-9": "aeneas",
    "aeneid-book-10": "aeneas", "aeneid-book-11": "aeneas", "aeneid-book-12": "aeneas",
    # love and transformation
    "arachne-myth": "love-and-transformation", "aphrodite-adonis": "love-and-transformation",
    "pygmalion": "love-and-transformation", "cupid-and-psyche": "love-and-transformation",
    "niobe-myth": "love-and-transformation", "actaeon-myth": "love-and-transformation",
    "callisto-myth": "love-and-transformation", "orion-myth": "love-and-transformation",
    "midas": "love-and-transformation", "marsyas-myth": "love-and-transformation",
    "pan-syrinx": "love-and-transformation", "echo-narcissus": "love-and-transformation",
    "europa-myth": "love-and-transformation", "apollo-daphne": "love-and-transformation",
    "apollo-hyacinthus": "love-and-transformation", "apollo-coronis": "love-and-transformation",
    "birth-of-asclepius": "love-and-transformation", "apollo-cyrene": "love-and-transformation",
    "aristaeus-myth": "love-and-transformation", "pan-echo": "love-and-transformation",
    "ganymede-myth": "love-and-transformation", "dionysus-pirates": "love-and-transformation",
    "dionysus-icarius": "love-and-transformation", "polyphemus-galatea": "love-and-transformation",
    "tereus-procne-philomela": "love-and-transformation",
    "orpheus-eurydice": "love-and-transformation",
    "pyramus-and-thisbe": "love-and-transformation", "baucis-and-philemon": "love-and-transformation",
    "hero-and-leander": "love-and-transformation",
    # roman legend
    "picus-canens": "roman-legend", "vertumnus-pomona": "roman-legend",
    "romulus-and-remus": "roman-legend", "founding-of-rome": "roman-legend",
    "rape-of-the-sabine-women": "roman-legend", "numa-egeria": "roman-legend",
    "horatius-myth": "roman-legend", "sibyl-cumae": "roman-legend",
    "rape-of-lucretia": "roman-legend",
}

for _i in range(1, 25):
    MYTH_CYCLE["odyssey-book-%d" % _i] = "returns"
