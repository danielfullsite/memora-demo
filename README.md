# Memora demo

This repository is a test of [Memora Checks](https://github.com/danielfullsite/memora-checks). The shop is invented: it has twelve help pages and 48 questions, to show the comment that Memora Checks leaves on a pull request. Nothing here is a real store, customer or policy.

- `docs/` holds twelve help pages.
- `shop/search.py` finds the section that answers a question, with the full-text index of LanceDB.
- `retrieval-check/questions.json` holds 48 questions and the section each one should find.

On every pull request, GitHub asks the questions on the target branch and on the change. If a question stops finding its page, one comment says which one, what it found before and what it finds now. If nothing changes, there is no comment.

This repository uses a test build of Memora Checks from `wheels/`, because the version with the comment is not released yet.
