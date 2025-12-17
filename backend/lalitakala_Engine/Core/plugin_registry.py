"""
Plugin Registry - Factory for pattern analyzers
Part of Lalita Kala - lalitakala.ai
"""
from typing import Dict, Type, List
from .base_analyzer import BasePatternAnalyzer, PatternType

class PluginRegistry:
    """Central registry for all pattern analyzer plugins"""
    _analyzers: Dict[PatternType, Type[BasePatternAnalyzer]] = {}
    @classmethod
    def register(cls, pattern_type: PatternType,
    analyzer_class: Type[BasePatternAnalyzer]):
    ##Register a new analyzer plugin"""
        if pattern_type in cls._analyzers:
            raise ValueError(f"Analyzer for {pattern_type.value} already registered")
        if not issubclass(analyzer_class, BasePatternAnalyzer):
            raise TypeError(f"{analyzer_class.__name__} must inherit from BasePatternAnalyzer")
        cls._analyzers[pattern_type] = analyzer_class
        print(f"✓ Registered analyzer for: {pattern_type.value}")
        
    @classmethod
    def get_analyzer(cls, pattern_type: PatternType,config: Dict = None) -> BasePatternAnalyzer:
        ##Get analyzer instance for a pattern type"""
        if pattern_type not in cls._analyzers:
            supported = ', '.join([pt.value for pt in cls._analyzers.keys()])
            raise ValueError(
            f"No analyzer for: {pattern_type.value}. Supported: {supported}"
            )
        analyzer_class = cls._analyzers[pattern_type]
        return analyzer_class(config)
    
    @classmethod
    def list_supported_patterns(cls) -> List[PatternType]:
        ###List all supported pattern types"""
        return list(cls._analyzers.keys())
    
    @classmethod
    def is_supported(cls, pattern_type: PatternType) -> bool:
    ##Check if a pattern type is supported"""
        return pattern_type in cls._analyzers