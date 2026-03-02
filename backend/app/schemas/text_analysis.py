from pydantic import BaseModel
from typing import List, Dict


class TextAnalysisRequest(BaseModel):
    text: str


class WeakWord(BaseModel):
    word: str
    lemma: str
    pos: str
    frequency: float
    synonyms: List[str]


class TextAnalysisResponse(BaseModel):
    weak_words: List[WeakWord]
    word_frequency_counts: Dict[str, int]
    lexical_diversity_score: float
    total_words: int
    unique_words: int
