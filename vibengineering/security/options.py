from vibengineering.security.analyzer import SecurityAnalyzer
from vibengineering.security.grayswan.analyzer import GraySwanAnalyzer
from vibengineering.security.invariant.analyzer import InvariantAnalyzer
from vibengineering.security.llm.analyzer import LLMRiskAnalyzer

SecurityAnalyzers: dict[str, type[SecurityAnalyzer]] = {
    'invariant': InvariantAnalyzer,
    'llm': LLMRiskAnalyzer,
    'grayswan': GraySwanAnalyzer,
}
