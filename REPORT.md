# Project Report

## Merge Conflict & Resolution

The repository history contains the two competing versions of `schedule.md`, but not a saved conflict file with Git markers. The following is a reconstruction of the conflict; the branch labels are illustrative:

```text
<<<<<<< HEAD (merge_confilct_03)
routine is designed by me
=======
#This is routine file
>>>>>>> main
```

- The conflict was resolved by retaining the `routine is designed by me` description and removing the other version and all conflict markers.
- The resolved branch was committed as part of the merge work and merged into `main` through [PR #19](https://github.com/foyadhasancse/team-toolkit-15/pull/19).
- The result was pushed to `main` when the pull request was merged.

## Part 6 Screenshots

Add the Google Drive link containing the Part 6 screenshots here: **[ (https://drive.google.com/drive/folders/1iCZfr3oLPcgbeIQDlijC1uZNyRsGCzU0?usp=sharing) ]**. Set the sharing permission so the instructor can view the files.

## Project Deliverables

- **Release:** [v1.0](https://github.com/foyadhasancse/team-toolkit-15/releases/tag/v1.0)
- **Working program:** `calculator.py` (run instructions are in [README.md](README.md)).
- **Team profiles:** see the `team/` directory.
- **Issues and pull requests:** review the repository's [closed issues](https://github.com/foyadhasancse/team-toolkit-15/issues?q=is%3Aissue+is%3Aclosed) and [closed pull requests](https://github.com/foyadhasancse/team-toolkit-15/pulls?q=is%3Apr+is%3Aclosed). PR #11 includes an approval review.
- **Tests:** run `python3 -m unittest discover -s tests -v`.
