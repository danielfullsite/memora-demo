# Memora demo

[![Memora Checks for demo PR #14, PASS, 10/10 at k=5](reports/pr-14-badge.svg)](https://github.com/danielfullsite/memora-demo/actions/runs/52575544507/attempts/1) [![Memora Checks for demo PR #16, FAIL, 8/10 at k=5](reports/pr-16-badge.svg)](https://github.com/danielfullsite/memora-demo/actions/runs/52575543355/attempts/1)

[Read the passing report](reports/pr-14.md) · [Read the failed report](reports/pr-16.md) · **[Test one question of your own](https://danielfullsite.github.io/memora-checks/try/#en/one)** · [Probar en español](https://danielfullsite.github.io/memora-checks/try/#es/one)

Both badges link to specific runs of this fictional shop. Those runs checked the first **five** results. The two earlier examples below checked the first **two**.

**Would you ship a search change that missed two of your customers’ questions?** This fictional shop has five help pages and ten questions. Open the two pull requests to see what [Memora Checks](https://github.com/danielfullsite/memora-checks) found.

| Change | Questions that still found the right page in the top two results |
| --- | --- |
| [Ignore short words in search](https://github.com/danielfullsite/memora-demo/pull/1#issuecomment-8161522363) | **8/10** · Sale returns and shipping to Canada lost their sources. |
| [Edit the delivery time](https://github.com/danielfullsite/memora-demo/pull/2) | **10/10** · Every question kept its source. |

## What happens if the same bug comes back?

In [another test](https://github.com/danielfullsite/memora-demo/pull/14#issuecomment-8193272857), all ten questions found their sources again after the fix. We saved one question to watch on future changes — **Can I return a sale item?**

[The next time the bug appeared](https://github.com/danielfullsite/memora-demo/pull/16#issuecomment-8193435556), Memora linked the failure back to the earlier pull request. The returns question failed the check. The shipping question also lost its source, but it was still a draft, so it was only reported.

[Try one question without files](https://memora.services/try?lang=en&utm_source=github#pair) · [Probar en español](https://memora.services/try?lang=es&utm_source=github#pair) · [Watch a question on future pull requests](https://github.com/danielfullsite/memora-checks/blob/v0.1.22/docs/guides/pr-comment.md#watch-for-good-what-broke-once)

If this helped you decide what to test, [star Memora Checks](https://github.com/danielfullsite/memora-checks) to find it again before your next search change.

## Inside the demo

- `docs/` holds five short help pages.
- `shop/search.py` finds the page that answers a question.
- `retrieval-check/questions.json` holds ten questions and the page each one should find.

The [GitHub Action](https://github.com/danielfullsite/memora-checks/blob/main/docs/guides/github-action.md) compares the search results on the base branch and the proposed change. It checks which pages the search retrieved. The wording of a generated answer needs its own test.

