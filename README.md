# PC-12244. A necessary localization threshold for Eulerian growth

Read proof.md for a conditional bound on the dimensionless maximal Lyapunov exponent and sharpness of its instantaneous production factor for arbitrary prescribed limiting perturbation fourth moment. These statements refer to incompressible periodic velocity fields. They do not determine the true Reynolds exponent.

The verifier requires standard-library Python 3 with assertions enabled. It uses exact rational arithmetic to check the stress projection and energy constants in 496 Fourier direction and vector combinations, the compatible tensor mixtures and the curl directions. It also checks decreasing projection discrepancies at selected shifted frequencies. The construction at arbitrarily high frequencies is proved analytically.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Some earlier batch commands cover several problems. Earlier screening results need not be part of the proof. Event names beginning with C refer to Codex, A to Antigravity. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
