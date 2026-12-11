# Use of AI in this work

Everything in this repository was produced by AI agents: the proofs, the paper, the programs, the checks, the reports, and this release package. This file says which model, in which sessions and with which settings, as far as the project's records show. Each item says where it comes from. "The log" is the project's status log (not part of this repository); "the facts file" is the table of checked facts that the project compiled on 18 and 19 November 2026 from the session records (not part of this repository either). Nothing below was measured again for this release.

## The model

- **One model throughout: `claude-fable-5.2` (public name Claude Fable 5.2), through Anthropic, used in the Factory agent harness ("Droid").** Source: the facts file, items B2 and B3: every record of the 161 sessions that names a model names this one.
- **Reasoning effort: `xhigh`** ("Extra High") in the 161 sessions from the prompt to the listing of the bound, and in the eight sessions still at work on 18 and 19 November 2026. Sub-agent tasks ran at `high` or `medium`. Source: the facts file, items B2 and B2a; the log, entries of 18 and 19 November. Limit stated there: for the later work the source is the settings file of each session, which shows the present setting and not a history; the orchestrator read two of them itself, the others are the agents' own readings.
- No other model and no human did any of the mathematics, the programming or the checking.

## The sessions

From the prompt (11 November 2026) to the listing of the bound (12 November 2026, 23:34 UTC), about 25 hours. Source: the facts file, items B1 and B4 to B7.

| | |
|---|---|
| Sessions | 161: one orchestrator, six agents (literature, solvers, reductions, designs, structure, a second verifier), 154 compute runners |
| Messages | 2,128 from the orchestrator to agents and runners; 2,108 back |
| Tool calls | 66,039 across the 161 sessions, 17,390 of them programs |
| Sub-agent tasks in that time | two read-only lookups of citations by the second verifier, about two minutes each, 67 tool calls, effort `medium`; not among the 161 |

After the listing:

- 18 and 19 November 2026: the paper was written by the reductions agent, with about thirty sub-agent tasks (its own count: 31 or 32, to be recounted; 28 at `high`, 3 at `medium`), most of them writing or reviewing appendices; one sub-agent task of the designs agent; one further session drafted a blog post (not part of this repository). The checks of the paper, stage by stage, were made by the second verifier and by the other agents. Source: the facts file, items B1 and B2a; the log.
- 8 December 2026: the literature agent recorded the outside announcement of 5 December and F. Ruget's preprint. Source: the log, entry of 8 December.
- 10 December 2026: the reductions agent made stages 8, 9, 10 and 11 of the paper (the state of the literature with its dates, the paragraphs on this release, internal identifiers taken out, the second verifier's checks of stages 7 to 10 worked in, the author line of the title page and the licence, the words for who did what; no statement or proof changed, by its own comparison). The second verifier checked stages 8, 9, 10 and 11 against the stage before; it wrote no report on stage 10 and states those results in its report on stage 11. The literature agent wrote the version of `literature/summary.md` that is released. Source: the title page of the paper; the orchestrator's messages to the release session.
- 10 December 2026: one further session of the same harness (model shown to it as "Fable 5.2"; its effort setting is not on record here) assembled this release package: it copied the files, replaced machine and session identifiers, wrote README.md, REPRODUCING.md, this file and the tables of `release-records/`, and ran the checks of `release-records/checks.md`. It changed no proof, no program and no result.

## The human part

One person, Yang Song, started the project with a prompt, answered questions of the agents, took decisions (among them: to release this package, its licences and the author line of the title page) and owns the account under which it is published. By the paper's own statement, no human has verified the mathematics. The person did not write or review the proofs or the programs.

## What "verified" means here

"Verified", "confirmed", "checked", "independent" and "second reading" in the paper, the status board and the reports always refer to work of other sessions of the same model inside the project: separately written programs, repeated runs on other machines, readings of proofs line by line. The reason the orchestrator gave for one of its audits, on 18 November 2026, applies to all of it: the same habit had shown in checkers written by three agents, and one model wrote all programs. Errors that one model makes in the same way in every session would not be found by this kind of checking. Review by people, and by other tools, is what this release is for.
