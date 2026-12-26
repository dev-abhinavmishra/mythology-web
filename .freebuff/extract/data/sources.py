"""The study PDFs read for this project (all inside the Mythology folder), plus the Morford textbook."""

SOURCES = [
    {"key": "csk", "short": "CSK Morford Outline", "file": "Copy of CSK - Morford Mythology Outline.pdf",
     "folder": "Advanced Myth Guides", "pages": 62},
    {"key": "ovid", "short": "Ovid Outline", "file": "Dante_s Ovid Outline.pdf",
     "folder": "Advanced Myth Guides", "pages": 32},
    {"key": "iliad", "short": "Iliad with Nikhil", "file": "Iliad with Nikhil.pdf",
     "folder": "Advanced Myth Guides", "pages": 31},
    {"key": "odyssey", "short": "Odyssey with Nikhil", "file": "Odyssey with Nikhil Ranjan.pdf",
     "folder": "Advanced Myth Guides", "pages": 26},
    {"key": "aeneid", "short": "Aeneid with Nikhil", "file": "Aeneid with Nikhil Ranjan.pdf",
     "folder": "Advanced Myth Guides", "pages": 33},
    {"key": "morford", "short": "Morford Outline", "file": "Morford Outline.pdf",
     "folder": "Advanced Myth Guides", "pages": 15},
    {"key": "guide", "short": "Mythology Study Guide", "file": "myth_study_guide.pdf",
     "folder": "Beginner Study Guides", "pages": 9},
    {"key": "jason", "short": "Jason & the Argonauts", "file": "Copy of Copy of Jason and the Argonauts.pdf",
     "folder": "Heroes", "pages": 13},
    {"key": "hercules", "short": "Hercules", "file": "Copy of Hercules.pdf",
     "folder": "Heroes", "pages": 17},
    {"key": "labors", "short": "12 Labors of Hercules", "file": "Copy of The 12 Labors of Hercules.pdf",
     "folder": "Heroes", "pages": 20},
    {"key": "ages", "short": "Ages of Man", "file": "Copy of Ages of Man.pdf",
     "folder": "The Beginning and Other Deities", "pages": 5},
    # The Morford chapter worksheets (docx). The page number is the chapter number.
    {"key": "mnotes", "short": "Morford Chapter Notes",
     "file": "Morford Worksheets (Old and New Edition Notes)",
     "folder": "Morford Worksheets", "pages": 24},
    # Round 6: the full textbook, found at the top of the Mythology folder (PDF pages 1-832).
    {"key": "book", "short": "Morford & Lenardon, Classical Mythology (7th ed.)",
     "file": "Classical Mythology – Morford and Lenardon 7th Ed.pdf",
     "folder": "", "pages": 832},
]

# PDFs in the folder that were extracted and read but hold results tables, not study notes
RESULTS_PDFS = [
    ("Past Tests and Results/2022 NJCL Results.pdf", 182, "Not a study source: past results booklet, 2022"),
    ("Past Tests and Results/2023 NJCL Results.pdf", 380, "Not a study source: past results booklet, 2023"),
    ("Past Tests and Results/2024 NJCL Results.pdf", 201, "Not a study source: past results booklet, 2024"),
    ("Past Tests and Results/2025 NJCL Results.pdf", 164, "Not a study source: past results booklet, 2025"),
]
