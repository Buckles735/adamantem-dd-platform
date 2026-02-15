"""Confidence scoring utilities."""

from typing import Optional


class ConfidenceScorer:
    """Calculate confidence scores for analysis findings."""

    @staticmethod
    def calculate_confidence(
        supporting_evidence_count: int,
        source_quality_score: float = 0.8,
        model_confidence: float = 0.8,
    ) -> float:
        """Calculate overall confidence score.
        
        Args:
            supporting_evidence_count: Number of supporting data points
            source_quality_score: Quality of information sources (0-1)
            model_confidence: Model's internal confidence score (0-1)
            
        Returns:
            Overall confidence score between 0 and 1
        """
        if supporting_evidence_count == 0:
            return model_confidence * source_quality_score
        
        evidence_factor = min(1.0, supporting_evidence_count / 5.0)
        confidence = (evidence_factor + source_quality_score + model_confidence) / 3.0
        
        return min(1.0, max(0.0, confidence))

    @staticmethod
    def merge_scores(scores: list[float], weights: Optional[list[float]] = None) -> float:
        """Merge multiple confidence scores with optional weights.
        
        Args:
            scores: List of confidence scores
            weights: Optional list of weights (must sum to 1 if provided)
            
        Returns:
            Merged confidence score between 0 and 1
        """
        if not scores:
            return 0.0
        
        if weights is None:
            return sum(scores) / len(scores)
        
        if len(weights) != len(scores):
            raise ValueError("Number of weights must match number of scores")
        
        if abs(sum(weights) - 1.0) > 0.001:
            raise ValueError("Weights must sum to 1")
        
        return sum(score * weight for score, weight in zip(scores, weights))

    @staticmethod
    def scale_score(score: float, min_val: float = 0.0, max_val: float = 1.0) -> float:
        """Scale a confidence score to a different range.
        
        Args:
            score: Score between 0 and 1
            min_val: Minimum value of output range
            max_val: Maximum value of output range
            
        Returns:
            Scaled score
        """
        return min_val + score * (max_val - min_val)
