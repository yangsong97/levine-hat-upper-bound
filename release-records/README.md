# Release records

How this tree was made from the project's shared folder, and what differs.

| File | Content |
|---|---|
| `FILES.tsv` | every file taken from the folder: released path, bytes, sha256; folder path, bytes and sha256 there; sha256 in the paper's Appendix J; state (`byte-identical`, `changed`, or `extract` for the status board, of which only the board without its log is released); number of host names and of other identifiers replaced; number of members dropped |
| `CHANGED-MEMBERS.tsv` | every member of an archive (and every file of the paper's sources) that was changed, with its sha256 before and after |
| `LEFT-OUT.tsv` | files and members that are not in the release, with sha256 and reason |
| `PROGRAMS.tsv` | the files of `programs/`: sha256, sha256 in Appendix J (`artifacts-members.sha256` of the paper's sources), state |
| `build-summary.json` | counts of the build |
| `scan-report.md` | the scan for secrets and personal data: patterns, hit counts, what was done |
| `checks.md` | the checks run before the release, with outputs |
| `tools/` | `build_release.py` (made the tree), `verify_release.py` (proves that only the listed replacements and omissions were made), `scan.py` (the scanner), `assemble.py` (fills the documents and writes the manifest) |

## The licence texts

`LICENSE`: the MIT text of the SPDX licence list, `https://raw.githubusercontent.com/spdx/license-list-data/main/text/MIT.txt`, fetched on 10 December 2026 at 22:02 UTC (the fetched file: 1,078 bytes, sha256 `b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5`), with its line `Copyright (c) <year> <copyright holders>` replaced by `Copyright (c) 2026 Yang Song` and nothing else changed. `LICENSE-CC-BY-4.0`: `https://creativecommons.org/licenses/by/4.0/legalcode.txt`, fetched at the same time, 18,657 bytes, sha256 `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411`, unchanged.

## The replacement

In every file, also inside zip, tar.xz and xz containers:

- `mission-agent-<UUID>` and `mission-<UUID>` (host names of machines, also when cut after the first 8 digits) became `machine-<8 hex digits>`;
- every other UUID (identifiers of sessions and of the shared folder) became `id-<8 hex digits>`.

The 8 digits are the first digits of a salted sha256 of the identifier; the salt is not published. The same identifier has the same 8 digits everywhere, so "the same machine" and "different machines" can still be read off the logs. A container was rewritten only if something inside it changed. Paths of the form `/home/factory-user/...` were left: this is the account name of the machine image, not a person.

`python3 release-records/tools/verify_release.py FOLDER .` needs a copy of the project's folder (not public). It unpacks both sides and accepts a difference only if it is one of these replacements or a member of `LEFT-OUT.tsv`, and it checks that the map from identifiers to placeholders is one-to-one. Result for this tree: see `checks.md`.

Without the folder, a reader can still check from `FILES.tsv` that every file marked `byte-identical` has the sha256 that Appendix J prints.
