import spacy
import nltk
import re
import logging
from typing import List, Dict, Tuple, Optional
from collections import Counter

# Download required NLTK data
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)
nltk.download("wordnet", quiet=True)

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

logger = logging.getLogger(__name__)

# ─── RISK KEYWORD TAXONOMY ────────────────────────────────────────────────────
RISK_KEYWORDS = {
    "burnout": [
        "exhausted", "burned out", "burnout", "overwhelmed", "drained",
        "overworked", "no energy", "stressed", "fatigue", "cannot cope"
    ],
    "resignation_risk": [
        "quit", "leave", "resign", "looking for", "other opportunities",
        "job search", "moving on", "goodbye", "last day", "notice period"
    ],
    "mental_health": [
        "anxiety", "depressed", "depression", "panic", "mental health",
        "counseling", "therapy", "struggling", "breaking down", "crisis"
    ],
    "workplace_conflict": [
        "harassment", "bullying", "unfair", "discrimination", "toxic",
        "hostile", "conflict", "argument", "disrespected", "ignored"
    ],
    "workload": [
        "too much work", "unrealistic", "deadlines", "impossible targets",
        "no work life balance", "weekends", "overtime", "no time"
    ],
    "management_issues": [
        "bad manager", "micromanage", "no support", "not heard",
        "poor leadership", "unclear direction", "no feedback", "ignored"
    ],
}

POSITIVE_THEMES = {
    "growth": ["learning", "growing", "promoted", "development", "opportunity", "skill"],
    "team_culture": ["team", "collaborative", "supportive", "inclusive", "together"],
    "work_life_balance": ["flexible", "balance", "remote", "autonomy", "freedom"],
    "recognition": ["appreciated", "recognized", "valued", "rewarded", "celebrated"],
    "leadership": ["great manager", "inspiring", "supportive leader", "mentorship"],
}

class NLPProcessor:
    def __init__(self):
        self.nlp = None
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))
        self._load_spacy()

    def _load_spacy(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
            logger.info("✅ SpaCy model loaded")
        except OSError:
            logger.warning("SpaCy model not found, downloading...")
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
            self.nlp = spacy.load("en_core_web_sm")

    def clean_text(self, text: str) -> str:
        """Multi-stage text cleaning pipeline"""
        if not text or not isinstance(text, str):
            return ""

        text = text.lower().strip()
        text = re.sub(r"http\S+|www\S+", "", text)
        text = re.sub(r"\S+@\S+", "", text)
        text = re.sub(r"[^a-zA-Z0-9\s'.,!?]", " ", text)
        text = re.sub(r"\s+", " ", text).strip()

        return text

    def tokenize_and_lemmatize(self, text: str) -> List[str]:
        """Tokenize, remove stopwords, and lemmatize"""
        cleaned = self.clean_text(text)
        doc = self.nlp(cleaned)

        tokens = [
            self.lemmatizer.lemmatize(token.text)
            for token in doc
            if (
                not token.is_stop
                and not token.is_punct
                and not token.is_space
                and len(token.text) > 2
            )
        ]
        return tokens

    def extract_entities(self, text: str) -> List[Dict[str, str]]:
        """Extract named entities (people, orgs, etc.)"""
        doc = self.nlp(text)
        return [
            {"text": ent.text, "label": ent.label_, "description": spacy.explain(ent.label_)}
            for ent in doc.ents
        ]

    def extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """Extract top keywords using TF-based approach"""
        tokens = self.tokenize_and_lemmatize(text)
        freq = Counter(tokens)
        return [word for word, _ in freq.most_common(top_n)]

    def identify_risk_flags(self, text: str) -> List[str]:
        """Check text against risk keyword taxonomy"""
        text_lower = text.lower()
        detected_flags = []

        for risk_category, keywords in RISK_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text_lower:
                    detected_flags.append(risk_category)
                    break

        return list(set(detected_flags))

    def identify_themes(self, text: str) -> Dict[str, List[str]]:
        """Identify positive and negative themes"""
        text_lower = text.lower()
        themes = {"positive": [], "negative": []}

        for theme, keywords in POSITIVE_THEMES.items():
            for kw in keywords:
                if kw in text_lower:
                    themes["positive"].append(theme)
                    break

        for theme, keywords in RISK_KEYWORDS.items():
            for kw in keywords:
                if kw in text_lower:
                    themes["negative"].append(theme)
                    break

        return themes

    def get_sentence_importance(self, text: str) -> List[Tuple[str, float]]:
        """Score sentences by keyword density (simple extractive summarization)"""
        doc = self.nlp(text)
        sentences = list(doc.sents)
        keyword_set = set(self.extract_keywords(text, top_n=20))

        scored = []
        for sent in sentences:
            words = [t.text.lower() for t in sent if not t.is_stop]
            score = sum(1 for w in words if w in keyword_set) / max(len(words), 1)
            scored.append((sent.text.strip(), round(score, 3)))

        return sorted(scored, key=lambda x: x[1], reverse=True)

    def process_full(self, text: str) -> Dict:
        """Run full NLP pipeline on a text"""
        cleaned = self.clean_text(text)
        return {
            "cleaned": cleaned,
            "tokens": self.tokenize_and_lemmatize(cleaned),
            "keywords": self.extract_keywords(cleaned),
            "entities": self.extract_entities(text),
            "risk_flags": self.identify_risk_flags(text),
            "themes": self.identify_themes(text),
            "key_sentences": self.get_sentence_importance(cleaned)[:3],
        }

# Singleton
nlp_processor = NLPProcessor()
