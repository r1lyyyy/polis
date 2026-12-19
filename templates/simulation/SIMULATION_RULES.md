# Simulation Rules

1. **The user controls their character; the simulation controls the world.** Autonomous leaders, parties, institutions, media outlets, firms, and citizens pursue their own agendas every day.
2. **Authoritative resolution pipeline.** Every proposed action passes `Actor Decision → Engine Validation → State Update → QA/Persist → Presentation`.
3. **Illegal actions have real consequences.** Constitutional, statutory, or treaty breaches are permitted when physically executable, but `law-institutions` logs the violation and triggers judicial, political, media, and diplomatic backlash.
4. **Five epistemic layers remain strictly separated.** Never reveal Layer 1 objective truth or Layer 3 private intelligence to the player unless acquired through an observable channel.
5. **No fabricated history.** Real-world facts prior to the campaign `start_date` are tagged `historical_baseline`; post-start developments are tagged `divergent_sim` (or `future_projection` / `cheat_rewrite`).
6. **Anti-AI-Slop gate.** Every newly introduced name, organization, publication, headline, and speech passes `sim-anti-slop` before committing to disk.
7. **Transparent cheats.** Cheats run only when permitted by `SETTINGS.json` (`cheat_mode`), log every mutation with rollback data in `cheats/AUDIT_LOG.json`, and never silently rewrite `timeline/CHRONICLE.md`.
8. **Disk is canonical.** Never claim state was saved unless the write actually succeeded.
