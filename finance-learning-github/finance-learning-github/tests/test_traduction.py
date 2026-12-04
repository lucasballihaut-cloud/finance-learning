"""La version anglaise doit avoir exactement la même structure que la version française
(mêmes identifiants, mêmes bonnes réponses), pour que la progression soit commune aux deux langues."""
import pytest

from contenu import NOMS_MODULES, lexique_flashcards, part


@pytest.mark.parametrize("name", NOMS_MODULES)
def test_module_meme_structure(name):
    fr, en = part(name, "fr").MODULE, part(name, "en").MODULE
    assert fr["id"] == en["id"] and fr["icone"] == en["icone"]
    for key in ("chapitres", "quiz", "flashcards"):
        assert [x["id"] for x in fr[key]] == [x["id"] for x in en[key]], key
    for a, b in zip(fr["chapitres"], en["chapitres"]):
        assert a.get("widget") == b.get("widget") and len(b["points_cles"]) >= 1 and b["contenu"].strip()
    for a, b in zip(fr["quiz"], en["quiz"]):
        assert (a["type"], a["reponse"], a.get("tolerance")) == (b["type"], b["reponse"], b.get("tolerance")), a["id"]
        if a["type"] == "qcm":
            assert len(a["choix"]) == len(b["choix"]), a["id"]
        assert b["question"] and b["explication"]
    for b in en["flashcards"]:
        assert b["recto"] and b["verso"]


def test_entretiens_brainteasers():
    fr, en = part("entretiens", "fr"), part("entretiens", "en")
    assert len(fr.METIERS) == len(en.METIERS) and len(fr.TYPES) == len(en.TYPES)
    m = dict(zip(fr.METIERS, en.METIERS))
    ty = dict(zip(fr.TYPES, en.TYPES))
    assert [q["id"] for q in fr.QUESTIONS] == [q["id"] for q in en.QUESTIONS]
    th = dict(zip(fr.THEMES, en.THEMES))
    for a, b in zip(fr.QUESTIONS, en.QUESTIONS):
        assert ty[a["type"]] == b["type"] and [m[x] for x in a["metiers"]] == b["metiers"], a["id"]
        assert th[a["theme"]] == b["theme"], a["id"]
    assert len(fr.QUESTIONS) >= 100
    fr, en = part("brainteasers", "fr"), part("brainteasers", "en")
    niv = dict(zip(fr.NIVEAUX, en.NIVEAUX))
    assert [b["id"] for b in fr.BRAINTEASERS] == [b["id"] for b in en.BRAINTEASERS]
    th = dict(zip(fr.THEMES, en.THEMES))
    for a, b in zip(fr.BRAINTEASERS, en.BRAINTEASERS):
        assert niv[a["niveau"]] == b["niveau"] and th[a["theme"]] == b["theme"], a["id"]
    assert sum(b["theme"] == fr.THEMES[1] for b in fr.BRAINTEASERS) >= 20


def test_lexique():
    fr, en = part("lexique", "fr"), part("lexique", "en")
    assert len(fr.LEXIQUE) == len(en.LEXIQUE) and len(fr.CATEGORIES) == len(en.CATEGORIES)
    cat = dict(zip(fr.CATEGORIES, en.CATEGORIES))
    for a, b in zip(fr.LEXIQUE, en.LEXIQUE):
        assert cat[a["categorie"]] == b["categorie"], a["terme"]
        assert bool(a["exemple"]) == bool(b["exemple"]), a["terme"]
    assert [c["id"] for c in lexique_flashcards("fr")] == [c["id"] for c in lexique_flashcards("en")]


def test_culture():
    fr, en = part("culture", "fr"), part("culture", "en")
    assert (fr.LANG, en.LANG) == ("fr", "en")
    for key in ("MONDE", "BANQUES_CENTRALES", "INSTITUTIONS", "INDICES", "DEVISES", "SOURCES"):
        a, b = getattr(fr, key), getattr(en, key)
        assert len(a) == len(b) and all(len(x) == len(y) for x, y in zip(a, b)), key
    assert [m[3] for m in fr.MONDE] == [m[3] for m in en.MONDE]
    assert [b[3] for b in fr.BANQUES_CENTRALES] == [b[3] for b in en.BANQUES_CENTRALES]
    assert [d[2] for d in fr.DEVISES] == [d[2] for d in en.DEVISES]
    assert len(fr.PAR_ZONE) == len(en.PAR_ZONE)
    for za, zb in zip(fr.PAR_ZONE.values(), en.PAR_ZONE.values()):
        assert [[v for _, v in top] for _, top in za] == [[v for _, v in top] for _, top in zb]
    assert en.UE in [p for zone in en.PAR_ZONE.values() for p, _ in zone]


def test_strategies():
    import strategies as eng
    fr, en = part("strategies", "fr"), part("strategies", "en")
    assert list(fr.FICHES) == list(eng.STRATS) == list(en.FICHES)
    assert len(eng.STRATS) == 30
    for sid in eng.STRATS:
        assert set(fr.FICHES[sid]) == set(en.FICHES[sid])
        assert all(fr.FICHES[sid].values()) and all(en.FICHES[sid].values())
    assert set(fr.CATEGORIES) == set(en.CATEGORIES) == set(eng.CATEGORIES)
