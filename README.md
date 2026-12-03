# DSA 2026 — Assignment Submissions

Data Structures and Algorithms, Addis Ababa University, Software Engineering.

- **Student:** Biruk Yacob
- **Student ID:** UGR-9805-17
- **Instructor:** Nahom Senay

Each assignment lives in its own numbered folder with its own README.
Every submission is tagged `submit-<folder>` on the last commit before the
deadline; the link handed in on Classroom points at that tag or commit, so the
graded state never moves even if the repo keeps changing.

## Assignments

| #  | Assignment                       | Status                           |
|----|----------------------------------|----------------------------------|
| 01 | [Analog Clock](01-analog-clock/) | Submitted on Classroom, graded   |
| 02 | [Music Player](02-music-player/) | In progress                      |
| 03 | [HTML Tag Validators](03-html-tag-validators/) | In progress |

## Submitting

```sh
./scripts/submit.sh 02-music-player
```

Tags the current `HEAD` as `submit-02-music-player`, pushes the tag, and prints
the link to paste into Classroom. Run it before the deadline; no commits after it.
