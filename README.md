# Memora demo

This repository is a test of [Memora Checks](https://github.com/danielfullsite/memora-checks). The shop is invented: it has five help pages and ten questions, to show the comment that Memora Checks leaves on a pull request. Nothing here is a real store, customer or policy.

- `docs/` holds five short help pages.
- `shop/search.py` finds the page that answers a question.
- `retrieval-check/questions.json` holds ten questions and the page each one should find.

On every pull request, GitHub asks the ten questions on the main branch and on the change. If a question stops finding its page, one comment says which one, what it found before and what it finds now. If nothing changes, there is no comment.

It uses [the GitHub Action of Memora Checks](https://github.com/danielfullsite/memora-checks/blob/github-action/docs/guides/github-action.md): the two short files in `.github/workflows/`.
