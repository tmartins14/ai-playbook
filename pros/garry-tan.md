# Garry Tan
Last checked: 2027-01-01

## Who
President and CEO of Y Combinator, and a hands-on builder who shares his own AI coding setup. ([gstack](https://github.com/garrytan/gstack))

## What he pushes
- Role-based skills: Claude Code playing CEO, engineer and code reviewer in turn, packaged as gstack under an MIT licence. ([TechCrunch](https://www.techcrunch.com/2026/03/17/why-garry-tans-claude-code-setup-has-gotten-so-much-love-and-hate/))
- Sharing exact setups so others can copy a working process, not just tips. ([gstack](https://github.com/garrytan/gstack))

## Latest
- 2027-01-01: gstack 1.117.0.0 adds `/benchmark --hunt`, which looks for slow code, times each fix against the original and checks that both give the same result. Ideas that fail a check or can't be told from noise are listed separately, not as wins. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2027-01-01: The same release cuts several planning skills to about a page each. `/office-hours` now looks for the one thing an idea depends on and says go, not like this, or find out first. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-30: gstack's README now reports that a test of its `/plan-ceo-review` skill showed no benefit. On 24 changes that were later undone, the skill was right on 5 and plain Claude Opus on 3, which the notes call too close to tell apart. ([gstack](https://github.com/garrytan/gstack))
- 2026-12-29: gstack 1.116.2.0 stops asking before an agent deletes project files, resets or force-pushes. By default it now refuses only commands that would wipe a disk, your home folder, or a system or personal folder. To get the checks back, type `/careful` in a session or turn on the `destructive_guard` setting for all of them. The release also has a security fix and asks everyone to update. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-29: The same release gives every install `/captain`, where one session leads several workers, each in its own copy of the project, under a daily spending limit you set. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-28: gstack 1.116.1.0 includes security fixes and asks everyone to update. If you use its side panel in your own Chrome, you now have to connect it once with a key. In Codex, its review skill now repairs the serious bugs it finds instead of only listing them. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-27: gstack 1.116.0.0 cuts `/gstack-ship`, which takes a branch to a pull request, from about twenty steps to six. Routine changes no longer get an AI reviewer; changes that would still do harm after being undone, such as deleted data, get two. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-27: The same release reports a test of its cheaper `/review` on 19 pull requests. It found 35 serious problems at $1.33 a run, one plain review by the same model found 25 at $0.46, and four plain reviews together found 44 at $1.84. The notes call the comparison with four plain reviews unclear. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-25: gstack 1.115.0.0 deletes its `/qa` and `/design-review` skills because plain requests did about as well or better for less money. In his team's tests, `/qa` and plain Claude Code each found 57 of 60 planted bugs, with `/qa` taking about twice the time and cost. The notes on [deleted skills](https://github.com/garrytan/gstack/blob/main/docs/cut-skills.md) spell out what the tests can't show. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-25: The same release drops review records and asks three questions before a merge: did tests pass on this exact commit, is a serious finding still open, and did a change that can't be undone get a second look? ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-24: gstack 1.114.1.0 has one top model from a different AI company read a whole `/autoplan` plan before you approve it, and brings you any serious point the two disagree on. The notes also report that its shorter `/qa` instructions cost about half as much in a small test, while plain Claude Code was still about twice as fast and cheap. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-23: gstack 1.114.0.0 cuts AI code review down to two reviewers, one attacking the change and one from a second model, and skips review for changes that can be undone. Fix loops no longer stop at a set count, so the notes warn that long unattended runs can cost more. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-22: gstack 1.113.2.0 blocks landing a change in several cases where a serious review finding was still open; the notes call it a partial fix. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-18: gstack 1.113.1.0 adds a principle to its ETHOS file: a failed evaluation is an engineering lead to diagnose, not a reason to weaken the check, rerun until green or ship unverified. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-12-18: gstack 1.113.0.0 adds an optional `/complexity-killer` skill that looks for ways to simplify a codebase and its review process. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-03-12: Released gstack. It drew praise and pushback; critics said it was "a bunch of prompts" that got attention because of his title. ([TechCrunch](https://www.techcrunch.com/2026/03/17/why-garry-tans-claude-code-setup-has-gotten-so-much-love-and-hate/))
- Ongoing: gstack keeps shipping releases. ([gstack](https://github.com/garrytan/gstack))

## Changelog
- 2027-01-01: Added gstack 1.117.0.0.
- 2026-12-31: Checked; no new release and no notable new items.
- 2026-12-30: Added the `/plan-ceo-review` test result.
- 2026-12-29: Added gstack 1.116.2.0.
- 2026-12-28: Added gstack 1.116.1.0.
- 2026-12-27: Added gstack 1.116.0.0.
- 2026-12-26: Checked; no notable new items.
- 2026-12-25: Added gstack 1.115.0.0.
- 2026-12-24: Added gstack 1.114.1.0.
- 2026-12-23: Added gstack 1.114.0.0.
- 2026-12-22: Added gstack 1.113.2.0.
- 2026-12-21: Checked; no notable new items.
- 2026-12-19: Added gstack 1.113.1.0.
- 2026-12-18: Added gstack 1.113.0.0.
- 2026-12-16: Page created.
