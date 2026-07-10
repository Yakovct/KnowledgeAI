from enum import Enum


class QueryIntent(str, Enum):
    GREETING = "GREETING"
    QUESTION = "QUESTION"
    SUMMARY = "SUMMARY"
    STUDY = "STUDY"


GREETINGS = {
    "hi",
    "hello",
    "hey",
    "yo",
    "sup",
    "good morning",
    "good evening",
    "good afternoon",
    "thanks",
    "thank you",
    "bye"
}


SUMMARY_PATTERNS = [
    "summarize all",
    "summarize everything",
    "summarize my documents",
    "summarize my files",
    "overall summary",
    "overview of all documents"
]


STUDY_PATTERNS = [
    "generate flashcards",
    "create flashcards",
    "quiz me",
    "generate interview questions",
    "create interview questions"
]


class IntentRouter:

    @staticmethod
    def classify(query: str):

        q = query.lower().strip()

        # Greeting
        if q in GREETINGS:
            return QueryIntent.GREETING

        # Summary feature
        if any(pattern in q for pattern in SUMMARY_PATTERNS):
            return QueryIntent.SUMMARY

        # Study feature
        if any(pattern in q for pattern in STUDY_PATTERNS):
            return QueryIntent.STUDY

        # Default
        return QueryIntent.QUESTION