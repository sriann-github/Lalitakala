"""
Base Pattern Analyzer - Abstract interface for all art forms
Part of Lalita Kala - lalitakala.ai
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, List
from enum import Enum
from dataclasses import dataclass, field

class PatternType(Enum):
##Supported art form types
    KOLAM = "kolam"
    MANDALA = "mandala"
    RANGOLI = "rangoli"
    CARNATIC_MUSIC = "carnatic_music"
    
@dataclass
class AnalysisResult:
##Standardized analysis result across all art forms
    pattern_type: PatternType
    accuracy_score: float = 0.0
    feedback: List[str] = field(default_factory=list)
    detected_features: Dict[str, Any] = field(default_factory=dict)
    suggestions: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    def to_dict(self) -> Dict[str, Any]:
    ##Convert to dictionary for API responses
        return {
        'pattern_type': self.pattern_type.value,
        'accuracy_score': self.accuracy_score,
        'feedback': self.feedback,
        'detected_features': self.detected_features,
        'suggestions': self.suggestions,
        'metadata': self.metadata
        }
class BasePatternAnalyzer(ABC):
##Abstract base class for all pattern analyzers
    @property
    @abstractmethod
    def pattern_type(self) -> PatternType:
    ##Return the art form type
        pass
    @abstractmethod
    def validate_input(self, input_data: Any) -> bool:
    ##Validate input data format
        pass
    @abstractmethod
    def extract_features(self, input_data: Any) -> Dict[str, Any]:
    ##Extract features from input
        pass
    @abstractmethod
    def analyze_pattern(self, input_data: Any) -> AnalysisResult:
    ##Main analysis method
        pass
    @abstractmethod
    def compare_with_reference(self, user_input: Any, reference: Any) -> AnalysisResult:
    ##Compare user's attempt with reference
        pass
    @abstractmethod
    def generate_feedback(self, analysis_result: AnalysisResult) -> List[str]:
    ##Generate human-readable feedback
        pass
    @abstractmethod
    def get_difficulty_level(self, input_data: Any) -> int:
    ##Rate difficulty (1-10)
        pass