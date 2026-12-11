# Scan for secrets and personal data

Release agent, 10 December 2026. Everything here is computed by `release-records/tools/scan.py` unless it says otherwise. The scanner reads every file as bytes and goes into zip, tar.xz, xz and gz containers, also nested ones, and into the text of PDF files (through `pdftotext`). The regular expressions are in the head of the program.

## Two scans

1. **The project's folder**, before anything was built (17:13 UTC, with stage 7 of the paper): 1,795 files (all documents except the blog drafts and the task files), zip containers opened. (This first scan did not yet open xz containers or PDF text; the scan of the tree does.)
2. **The tree of the release**, after the build: 1511 files.

| Pattern | What it looks for | Folder: hits in files | Release tree: hits in files |
|---|---|---|---|
| `email` | e-mail addresses | 2 in 2 | 0 in 0 |
| `github_token` | GitHub tokens (ghp_, gho_, ghu_, ghs_, ghr_, github_pat_) | 0 in 0 | 0 in 0 |
| `api_key` | API keys (sk-, fk-, AKIA, xox?-, AIza) | 0 in 0 | 0 in 0 |
| `private_key` | private key blocks | 0 in 0 | 0 in 0 |
| `bearer` | Bearer tokens | 0 in 0 | 0 in 0 |
| `secret_assign` | api_key= / secret= / password= / access_token= / auth_token= with a value | 0 in 0 | 0 in 0 |
| `env_token` | names of environment variables ending in TOKEN, SECRET, API_KEY, PASSWORD | 0 in 0 | 0 in 0 |
| `uuid` | UUIDs (identifiers of sessions, machines, the shared folder) | 2419 in 635 | 0 in 0 |
| `user_id` | user_, org_, sess_, session_, computer_, machine_, env_ followed by 16 or more characters | 0 in 0 | 0 in 0 |
| `url` | URLs (http, https) | 139 in 12 | 114 in 18 |
| `ipv4` | IPv4 addresses | 0 in 0 | 5 in 3 |
| `home_path` | paths /home/NAME and /Users/NAME | 9044 in 196 | 2645 in 257 |
| `hostname_kw` | lines with hostname, nodename, uname -n, machine id, session id, sandbox id | 33 in 24 | 29 in 22 |
| `internal_host` | names ending in .internal, .local, .lan, .corp, .svc, .cluster; ip-a-b-c-d | 1 in 1 | 0 in 0 |
| `owner_name` | the owner's name and account name | 148 in 37 | 334 in 91 |
| `factory` | factory.ai, "droid space", ".factory/" | 442 in 98 | 400 in 108 |
| `mission_host` | host names of the machines (mission-…, mission-agent-…) | not searched | 0 in 0 |
| `placeholder` | the placeholders machine-xxxxxxxx, id-xxxxxxxx | not searched | 706 in 382 |
| `transcript` | names of transcript files (.jsonl) | not searched | 101 in 28 |

"Files" counts top-level files; a zip with hits in forty members counts once.

## What the hits are, and what was done

- **Secrets: none.** No token, key, password or bearer string in either scan. The two "e-mail" hits of the folder scan were random bytes inside compressed data of a nested archive (two strings of the form of an address, not addresses); the tree scan, which decompresses that archive, has none.
- **Machine and session identifiers: replaced.** Host names of the machines of the jobs (`mission-agent-<UUID>`, `mission-<UUID>`) and bare UUIDs (sessions, the shared folder) were replaced by placeholders. `verify_release.py` counts them exactly (the counts are in `checks.md`, section 1). The scanner's own pattern for placeholders finds 706 strings, 167 distinct; it also matches a few ordinary strings of the same form. UUIDs left in the tree: 0. Host names left: 0. (The first staging, with stage 7 of the paper, had one UUID left, printed in the PDF; stage 8 of the paper took it out.)
- **A screen for personal data about third parties** runs in `build_release.py` on every member of every released file, also inside archives. Its rules are kept in a private file and are not published. A match in a document that was added beyond the manifest of Appendix J holds the document back until the orchestrator of the project decides; a match elsewhere is reported to it. State of this build: held back 0; matches elsewhere 0; cleared after a decision 2 document(s) and 3 exact phrase(s).
- **User ids, IP addresses, internal host names: none** in the tree.
- **Paths `/home/factory-user/...`: left.** This is the account name of the machine image, the same on every machine; it names no person. The single hit `/home/fa` is a log line cut short by the program that wrote it.
- **The owner's name and account name: left.** The owner is the author of the paper, named on its title page and in the README; the account name stands in every link to the earlier repository.
- **URLs** in the tree, by host: https://github.com (48), https://hal.science (22), http://stanwagon.com (9), https://arxiv.org (8), https://blog.tanyakhovanova.com (8), https://mathoverflow.net (7), https://math.colgate.edu (3), https://raw.githubusercontent.com (2), https://creativecommons.org (2), https://oeis.org (2), https://mathweb.ucsd.edu (1), https://gilkalai.wordpress.com (1), https://mathmondays.com (1). All are public pages cited as literature or the earlier repository. No internal URL.
- **Transcripts: none in the tree.** 28 files name a transcript file (`sessions/<id>.jsonl`, identifier replaced) and a few hold lists of tool calls that agents extracted from their own transcripts as evidence of source states (`transcript_4750.out`, `extract_states.out`, `d4search_states_transcript.out`). They contain commands, times and file hashes, no conversation.
- **Left out** (listed with hashes in `LEFT-OUT.tsv`): the copy of the earlier repository; eight members byte-identical to files of it; `literature/credit-and-review.md` (a table of named researchers); `STATUS-log-continued.md` (log of the status board); two reports with their reasons in the table; three compiled Python files and one compiled binary. Of the status board only the board is released (lines 1 to 111); its log (lines 112 to 155) is not. Not taken from the folder at all: `blog/`, `tao-repo/`, `tasks/`, the status logs, the working drafts of the paper, `sessions/`.
- **Names of other people** were not searched by pattern. The documents cite authors of the literature by name, as citations. The one document with a table of named researchers is left out.

## Limits of the scan

- It finds what its patterns describe. An identifier of another form (for example a host name that is neither `mission-…` nor a UUID) would not be found; the lines with `hostname` and `machine` were read by eye for such forms and none was seen.
- Containers other than zip, tar.xz, xz, gz and PDF text are read as raw bytes. The tree has no images.
- Zip and tar headers carry file dates, and tar headers the account name `factory-user`; these were left.
