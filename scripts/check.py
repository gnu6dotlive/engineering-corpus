#!/usr/bin/env python3
"""Source/static coherence only; no general certification."""
from pathlib import Path
from validate import check
from test_study_evidence import main as verify_study
from test_experiment_registry import main as verify_experiments
from test_challenges import main as verify_challenges
from test_replication_kit import check as verify_cuda05g
from test_gpu_compute_kit import check as verify_cuda05h
from test_gnu6_design import main as verify_design
from test_spine import main as verify_spine
from test_context import main as verify_context
from test_no_veil import main as verify_no_veil
from test_shell_export import main as verify_shell_export
from test_docs_bundle import main as verify_docs_bundle
from test_publication_lab import main as verify_publication_lab
from test_bilingual_lab import main as verify_bilingual_lab
from test_decision_lab import main as verify_decision_lab
from test_studio import main as verify_studio
from test_navigation import main as verify_navigation
import sys
errors, summary = check(Path(__file__).resolve().parents[1])
if errors:
    for error in errors: print('FAIL', error)
    sys.exit(1)
verify_study()
verify_experiments()
verify_challenges()
verify_cuda05g()
verify_cuda05h()
verify_design()
verify_spine()
verify_context()
verify_no_veil()
verify_shell_export()
verify_docs_bundle()
verify_publication_lab()
verify_bilingual_lab()
verify_decision_lab()
verify_studio()
verify_navigation()
print('CORPUS_CHECK_OK', ' '.join(f'{key}={value}' for key,value in summary.items()), 'scope=source_static_and_experiment_provenance')
