# Local TNBC evidence assistant

Run from this directory using Python 3.12. The LangGraph workflow in ask.py ranks local PubMed records with TF-IDF and FAISS. Synthesis uses the local Ollama chat endpoint on port 11434. No Bedrock credentials required.

Run the offline validation tests without a corpus or model.

    python -m unittest test_v5

For the original run, create a Miniforge environment named tnbc-literature with Python 3.12, activate it and run pip install -r requirements.txt. Supply records.jsonl and topic_shortlist.tsv locally. The 525-record snapshot and shortlist are excluded from Git. inputs.sha256 identifies the original files. The launcher checks both even though the default search uses only the JSONL. For a different collection, call python ask.py --records /path/to/records.jsonl and enter a question. Each record needs pmid, title, year, abstract and tracks (list).

    bash run_synthesis_v5.sh --evidence-only "DrugComb ALMANAC"
    bash run_synthesis_v5.sh --synth gpt-oss:latest "Which studies report transfer across screens?"
    bash run_synthesis_v5.sh --compare "Compare gene dependency results across all three TNBC splits."

Use --compare only for the CRISPR benchmark. It attaches a curated TranSynergy Table 5 paraphrase (doi:10.1371/journal.pcbi.1008653.t005) and fixed internal ALMANAC results. Full text is not automatically retrieved.

phase12_v5.csv gives pooled Spearman correlations for 6,583 observations across four TNBC lines. Baseline uses the combined predictions in Phase 12.6 reference.csv. M6 adds centered dependency features and M7 adds target interactions. M6 and M7 values come from metrics.csv. These internal splits do not establish independent validation. Drug mapping is provisional.

The checker validates source labels and some decimal strings. It cannot verify meaning, sign, metric assignment or statistical significance. Review the source passages before citing any output.
