# ==============================================================================
# Project     : biomedical-agentic-rag-bedrock
# File        : app/main.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

from .agents import run_agent

if __name__ == "__main__":
    question = "What evidence supports RTK and non-RTK kinase redundancy in breast cancer resistance?"
    result = run_agent(question)
    print(result)
