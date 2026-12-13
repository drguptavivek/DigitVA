"""Build resource/machine_translation_glossary.json from UI-pack and questionnaire glossaries.

Reads mobile/digitva-collect/src/strings/glossary-<code>.md (tables whose first
two columns are English and the chosen word) for core QUESTIONNAIRE_TERMS, and
merges resource/questionnaire_glossary.json (site-grounded VA questionnaire
vocabulary per locale, overriding or extending the core terms). Writes
{code: {english: word}} so Vertex drafting uses consistent plain-language terms.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "mobile/digitva-collect/src/strings"
Q_SRC = ROOT / "resource/questionnaire_glossary.json"
OUT = ROOT / "resource/machine_translation_glossary.json"


#: App-screen words (case, sync, draft...) would corrupt questionnaire text; only
#: the words the questionnaire itself uses are kept from glossary-<code>.md.
QUESTIONNAIRE_TERMS = {
    "cause of death", "consent", "death", "death registration", "deceased", "facility",
    "informant", "interview", "interviewer", "narrative", "respondent", "sex",
    "social autopsy", "verbal autopsy", "visit",
}

#: App-screen words never allowed from any source.
EXCLUDED_APP_TERMS = {
    "account", "backup", "case", "coder", "coding", "draft", "enrol", "export",
    "lock", "median", "pin", "profile", "queue", "release", "restore", "revoke",
    "sandbox", "send", "sign in", "sign out", "standalone", "submit", "sync",
    "unlock",
}


def main() -> None:
    glossary = {}
    for path in sorted(SRC.glob("glossary-*.md")):
        code = path.stem.split("-", 1)[1]
        pairs = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2 or not line.startswith("|") or cells[0] in ("English", "") or set(cells[0]) <= {"-"}:
                continue
            english = re.sub(r"\s*\(.*?\)", "", cells[0]).strip().lower()
            chosen = cells[1].split(" (")[0].strip()
            if english in QUESTIONNAIRE_TERMS and chosen:
                pairs[english] = chosen
        glossary[code] = pairs
    if Q_SRC.exists():
        extra = json.loads(Q_SRC.read_text(encoding="utf-8"))
        for code, terms in extra.items():
            pairs = glossary.setdefault(code, {})
            for english, chosen in terms.items():
                key = english.strip().lower()
                val = chosen.strip()
                if key and val and key not in EXCLUDED_APP_TERMS:
                    pairs[key] = val
    OUT.write_text(json.dumps(glossary, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print({code: len(p) for code, p in glossary.items()})


if __name__ == "__main__":
    main()
