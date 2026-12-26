"""Shared schema for the Mythology data modules."""

TYPES = [
    ("god", "God / goddess"),
    ("hero", "Hero / mortal"),
    ("monster", "Monster / creature"),
    ("place", "Place"),
    ("myth", "Myth / event"),
    ("group", "Group"),
]

PHASES = [
    ("creation", "Creation & the Titans",
     "From Chaos to the fall of the Titans", "Before the gods of Olympus"),
    ("olympians", "The Olympians",
     "The gods of Olympus, their realms and their myths", "Age of the Olympians"),
    ("heroes", "The Age of Heroes",
     "Perseus, Heracles, Theseus, Jason, Thebes and the heroes before Troy", "Age of Heroes"),
    ("trojan", "The Trojan War",
     "The judgement of Paris, the Iliad, and the fall of Troy", "The Trojan War"),
    ("returns", "The Returns",
     "The Nostoi, the Odyssey, and Aeneas' road to Italy", "The Returns"),
    ("legacy", "Rome & After",
     "Roman legend and the heritage of the heroes", "After the Returns"),
]


def E(key, title, type, phase, order, desc, tag, src, **kw):
    d = {"key": key, "title": title, "type": type, "phase": phase,
         "order": order, "desc": desc, "tag": tag, "src": src}
    d.update(kw)
    return d


# relation families used by the web page to colour and toggle edges
REL_FAMILY = {
    "parent": "family", "child": "family", "spouse": "family", "sibling": "family",
    "consort": "family", "counterpart": "family",
    "kills": "conflict", "fights": "conflict",
    "helps": "aid", "tricks": "aid",
    "member": "groups",
    "features": "myth", "setting": "myth", "founded": "myth", "at": "myth",
}

REL_LABEL = {
    "parent": ("Parent of", "Child of"),
    "spouse": ("Spouse of", "Spouse of"),
    "sibling": ("Sibling of", "Sibling of"),
    "consort": ("Lover / consort of", "Lover / consort of"),
    "kills": ("Killed", "Killed by"),
    "fights": ("Fought", "Fought"),
    "helps": ("Helped", "Helped by"),
    "tricks": ("Tricked / deceived", "Tricked by"),
    "counterpart": ("Roman counterpart", "Greek counterpart"),
    "member": ("Has member", "Member of"),
    "features": ("Features", "Appears in"),
    "setting": ("Set at", "Myths set here"),
    "founded": ("Founded", "Founded by"),
    "at": ("Place", "Linked figures"),
}
