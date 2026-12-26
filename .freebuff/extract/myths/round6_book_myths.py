"""Round 6: retellings for the myth entries added from the Morford textbook (7th ed.).

The stories are the local legends of ch. 25 (Pyramus and Thisbe, Hero and Leander, Baucis and
Philemon, Ovid's versions) and the Roman legend of Lucretia (ch. 26).
"""

MYTHS = {
    "pyramus-and-thisbe": {
        "hook": "Two young lovers of Babylon arrange a night meeting at Ninus' tomb, and a lioness decides their fate.",
        "lead": ["pyramus", "thisbe"],
        "sections": [
            {"title": "The two houses",
             "text": "[[pyramus]] and [[thisbe]] lived in [[babylon]] in two houses that shared one wall. They grew up together and fell in love, but their parents forbade the match. The only way they could speak was through a crack in the wall, and there they complained to each other until they resolved to meet by night at the tomb of [[ninus]] outside the city, by a cool spring under a mulberry tree."},
            {"title": "The lioness",
             "text": "[[thisbe]] reached the tomb first. A lioness came to the spring to drink, her mouth still red from a kill. Thisbe ran into a cave and dropped her veil. The lioness clawed the veil, then went away."},
            {"title": "The veil",
             "text": "[[pyramus]] arrived and found the blood-stained veil. He was sure Thisbe had been killed, and he blamed himself for coming late. He drew his sword and killed himself under the mulberry tree. Thisbe came out and found him dying; she took the sword and fell on it beside him. The mulberry tree, which had been white, was dyed dark red by their blood, and the two lovers were buried in one urn by their families."},
        ],
        "cast": [
            ["pyramus", "Young man of Babylon who kills himself at the tomb"],
            ["thisbe", "Young woman of Babylon who dies beside him"],
            ["ninus", "Legendary king whose tomb is the meeting place"],
        ],
        "places": ["babylon"],
        "terms": [],
        "variants": [
            {"text": "Ovid tells the tale in Metamorphoses 4, and it is the model of the medieval and Renaissance romance of the two lovers. Morford & Lenardon, ch. 25, p. 618, note that Ovid makes Pyramus and Thisbe a Babylonian local story and pairs it with the other lovers' legends."},
        ],
    },
    "baucis-and-philemon": {
        "hook": "An old Phrygian couple receive the gods when everyone else turns them away.",
        "lead": ["baucis", "philemon", "zeus"],
        "sections": [
            {"title": "The disguised gods",
             "text": "In [[phrygia]] the gods came down to earth and asked for a night's lodging. The rich houses turned them away, but the old couple [[baucis]] and [[philemon]] opened their hut and shared their small meal. They noticed that the wine jar filled itself, and when they tried to catch their last goose for dinner, the [[zeus|god]] stopped them."},
            {"title": "The flood and the wish",
             "text": "The gods told the couple to follow them up the mountain. Looking back, Baucis and Philemon saw their village flooded and their hut turned into a temple with golden pillars and a roof of thatch. Zeus asked what they wished for; they said that they had lived together and wished to die together, and that they asked to serve the temple while they lived."},
            {"title": "The two trees",
             "text": "Years later, when they were very old, the couple were standing in front of the temple talking about their lives. They saw each other covered in new leaves. Each made the same prayer as a trunk grew round the other's body, and they were both turned into trees. Ovid names the sanctuary as a place on the hill at nearby Tmolus in Lydia."},
        ],
        "cast": [
            ["baucis", "Old Phrygian woman, wife of Philemon"],
            ["philemon", "Old Phrygian man, husband of Baucis"],
            ["zeus", "Jupiter, the god who comes in disguise"],
            ["hermes", "Mercury, who arrives with Jupiter"],
        ],
        "places": ["phrygia"],
        "terms": [],
        "variants": [
            {"text": "Ovid tells the story in Metamorphoses 8. 611-724, as told by Lelex at a feast; Morford & Lenardon cite it in ch. 4 (p. 101) and in ch. 25 (p. 618) as a local legend of Phrygia."},
        ],
    },
    "hero-and-leander": {
        "hook": "Every night Leander swims the Hellespont toward Hero's lamp, until the wind drowns the light.",
        "lead": ["leander", "hero-sestus"],
        "sections": [
            {"title": "The priestess and the swimmer",
             "text": "[[leander]] was a young man of Abydos on the Asian side of the Hellespont; [[hero-sestus|Hero]] was a priestess of [[aphrodite|Venus]] at Sestus on the European side. They met at a festival of the goddess and fell in love. Each night Hero lit a lamp high in her tower so that Leander could swim the strait by its light."},
            {"title": "The storm",
             "text": "All one summer Leander swam to Hero and back before dawn. In the winter a great storm blew down the strait. The lamp was blown out by the wind, and Leander lost his way and drowned. In the morning the waves brought his body to the foot of the tower. Hero saw it and threw herself from the tower; the two were buried together in one grave."},
        ],
        "cast": [
            ["leander", "Young man of Abydos who swims to Hero"],
            ["hero-sestus", "Priestess of Aphrodite at Sestus"],
            ["aphrodite", "The goddess whose festival first brought them together"],
        ],
        "places": [],
        "terms": [],
        "variants": [
            {"text": "This is the local legend of the Hellespont (Muses bright buried, as Ovid and later poets tell it); Morford & Lenardon treat it with the local heroines of ch. 25 (p. 618)."},
        ],
    },
    "rape-of-lucretia": {
        "hook": "Sextus Tarquinius rapes Lucretia; her death makes Brutus draw the dagger and swear to end the kings.",
        "lead": ["lucretia", "sextus-tarquin", "brutus"],
        "sections": [
            {"title": "The challenge at the siege",
             "text": "During the siege of Ardea the sons of King [[tarquin-superbus]] and their friend [[collatinus]] argued about whose wife was the best. They rode back to Rome, and found Collatinus' wife [[lucretia]] spinning wool with her maids while the other wives feasted. She won the contest."},
            {"title": "The night",
             "text": "Some nights later [[sextus-tarquin]] came back to Collatia with a sword and a false claim of danger. In the dark he forced himself on Lucretia and threatened to kill her and a slave and leave them together if she resisted. When he had gone, she sent for her husband and her father, Sp. Lucretius, and told them what had happened. She made them swear that the wrong would be punished."},
            {"title": "The dagger",
             "text": "Lucretia had hidden a dagger under her dress. 'I will not allow this light to find the wickedness chained to my body; a woman who has lost her honour must die,' she said, and killed herself. [[brutus]], who was with them, drew the dagger from her wound and swore on it to drive out the Tarquins and never let a king rule Rome again. The people rose; Tarquinius Superbus and his family were expelled (509 BC), and Brutus and Collatinus became the first consuls."},
        ],
        "cast": [
            ["lucretia", "Roman noblewoman who kills herself after the rape"],
            ["sextus-tarquin", "Son of the king, who rapes Lucretia"],
            ["collatinus", "Husband of Lucretia, first consul"],
            ["brutus", "Who draws the dagger and swears to end the kings"],
            ["tarquin-superbus", "The king who is expelled"],
            ["tullia", "Wife of Tarquinius Superbus"],
        ],
        "places": ["rome"],
        "terms": [],
        "variants": [
            {"text": "Livy (1. 57-60) and Ovid (Fasti 2. 685-852) tell the story; Morford & Lenardon, ch. 26 (p. 660), make Lucretia's death the end of the kings of Rome and the start of the Republic."},
        ],
    },
}
