# CHANGELOG

## [0.1.0] - 2026-07-11

### Added

- Literature-aligned digit-target Attentional Blink RSVP task.
- Exact 50-ms item, 34-ms gap, 336-ms short, and 672-ms long timing.
- T2-present and T2-absent conditions with conditional T2 scoring.
- Deterministic item-level planning, QA, scripted simulation, and lag-sensitive sampler simulation.
- Evidence mappings, trigger plan, and TAPS v0.2.0 metadata.

### Changed

- Replaced the generic scaffold with a literature-derived RSVP state machine.

### Fixed

- Ensured custom trial plans are immutable and compatible with BlockUnit logging.
- Preserved scalar condition labels in CSV export while carrying the complete preplanned RSVP payload.


### 2026-12-12 audit

Keep the 34 practice trials for diagnostics. Filter is_practice before analyzing the 408 scored trials. Each abbreviated run has four practice and four scored trials. schedule_seed is 502026 for practice and 2026 + 1009 × block_idx for scored blocks. The web sampler follows Python's draw-without-replacement order. Both reports have a 5 s deadline in the research profile.

For T1-correct responses, t2_correct_given_t1 covers present trials and absence_correct_given_t1 covers absent trials. A missed T2 counts as incorrect. A missed T1 excludes that observation from the conditional rates. Compute blink magnitude as long minus short conditional accuracy on present trials. A missing denominator yields an undefined result, displayed as a dash. Gray-screen timings are nominal and require display calibration.
