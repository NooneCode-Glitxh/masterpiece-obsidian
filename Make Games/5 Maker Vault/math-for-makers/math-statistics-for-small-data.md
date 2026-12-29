---
description: 'Statistics for solo makers with small data: mean vs median, percentiles (p95/p99) for latency and frame times, confidence intervals in plain words, A/B tests and why tiny samples lie, regression to the mean, playtest and client-site numbers. Read before drawing a conclusion from a handful of measurements or users.'
tags: [math-for-makers]
updated: 2026-12-03
---
# Statistics for small data

Use when: reading benchmark or frame-time results, deciding if a change helped, judging playtest feedback from 5 people, comparing two site versions, reporting numbers to a client, tuning odds from observed spins.

## Pick the right summary
Example data, 10 request times in ms: `12 13 13 14 15 15 16 18 25 200`. Computed: mean 34.1, median 15, p95 121.25.
- Mean: sensitive to outliers; the single 200 drags it to 34. Good for totals and throughput.
- Median (p50): the typical case. Robust to outliers.
- Percentiles: "p95 = 121 ms" means 5% of requests are slower than that. Users feel the slow tail, so report p95 and p99 for latency, not the average. Games: "1% low" fps is the same idea.
- Method note: p95 of 10 numbers is an interpolation between the top two; with fewer than ~100 samples p99 is basically the max. Tools differ (nearest-rank vs linear interpolation); name the method if it matters.
- Never average percentiles across machines or runs; pool the raw samples, or keep histograms.
- Averages of ratios mislead (average of per-page percent changes is not the percent change of the total). Sum first, divide last.
```js
function pct(sorted, p) { const i = (sorted.length - 1) * p, lo = Math.floor(i), hi = Math.ceil(i);
  return sorted[lo] + (sorted[hi] - sorted[lo]) * (i - lo); }   // linear interpolation (numpy default); sort ascending first
```
Frame times: plot a histogram or the sorted worst 1%, and judge by ms per frame (16.7 ms = 60 fps, 6.9 ms = 144 fps). Averaging fps hides stutter; averaging ms does not.

## Spread and noise
- Standard deviation: typical distance from the mean. Standard error of a mean = `sd / sqrt(n)`; quadrupling the sample halves the error. That square root is the core reason small samples lie.
- Benchmark rules: warm up (discard the first runs), run N >= 10 times, report median and spread, change one thing at a time, same machine state (power plan, background apps).
- Compare means only if the difference is larger than a couple of standard errors; otherwise it is noise.

## Confidence intervals in plain words
A 95% interval is the range of true values that are consistent with what you measured. If you reran the study many times, about 95% of such intervals would contain the true value. It is not "95% chance the truth is inside this one" in strict terms, but "this is the plausible range" is the right working reading.

For a rate (clicks, wins, conversions) use the Wilson interval (better than the textbook formula for small n or rates near 0 or 1). Computed with z=1.96:
| Observed | n | 95% interval |
|---|---|---|
| 6 of 10 (60%) | 10 | 31% to 83% |
| 60 of 100 (60%) | 100 | 50% to 69% |
| 600 of 1000 (60%) | 1000 | 57% to 63% |
Same 60%, wildly different certainty. Ten playtesters saying "60% liked it" tells you almost nothing; it means the true rate is anywhere from a third to over four fifths.
```js
function wilson(k, n, z = 1.96) { const p = k / n, d = 1 + z*z/n, c = p + z*z/(2*n), a = z * Math.sqrt(p*(1-p)/n + z*z/(4*n*n));
  return [(c - a) / d, (c + a) / d]; }
```
Zero events in n trials does not prove the rate is zero. Rule of three: the 95% upper bound is about 3/n (standard rule; not re-sourced here). "0 crashes in 20 runs" still allows a ~15% crash rate.

## A/B tests and tiny samples
Sample size per variant to detect a change from rate p1 to p2 at 95% confidence and 80% power:
```
n per arm = (1.96 + 0.84)^2 * ( p1(1-p1) + p2(1-p2) ) / (p2 - p1)^2
```
Example, 5% to 6% conversion: about 8,150 visitors per variant. A solo-dev site or a client's local-business page with 300 visits a month cannot detect a small lift in any reasonable time. Options: test only big changes (rate doubling), use qualitative feedback (5 users reveal most usability problems; they do not measure rates), or just ship the sound design decision.
- Decide the sample size or the stopping date before starting. Peeking daily and stopping when it "looks significant" inflates false positives badly.
- Testing many variants or many metrics: some will look good by chance (20 comparisons at 5% gives about one false hit). Treat extras as ideas to retest.
- Statistically significant is not the same as big enough to matter; look at the interval, not just the p-value.
- Day-of-week and traffic-source effects: run variants at the same time, not week 1 vs week 2.

## Regression to the mean
Extreme results tend to be followed by more average ones with no intervention. A bug "fixed" right after the worst crash day, a player's lucky 10-win streak followed by normal play, a perk that looked amazing in its first 50 uses: much of that extremeness was luck. Test on fresh data; do not tune the economy on the best or worst observed session. The same effect makes "we improved the lowest-scoring level and it got better" weak evidence.

## Playtest numbers
Counting 5 testers finding a problem is a discovery tool; do not report percentages. Log events and compare funnels (reach level 2, quit time) over 30+ sessions before quoting rates; give the interval. Observed odds from play (win rate, drop rate) belong with the Monte Carlo approach in [[math-probability-and-expected-value]]: simulate 1M trials instead of relying on 200 real ones.

## Gotchas
- Survivorship: stats from users who stayed ignore those who left.
- Correlation is not cause: a feature used by retained players may be used because they are engaged.
- Percent change on small bases: 1 to 2 crashes is "+100%". Report counts and rates.
- Outlier removal: removing the 200 ms is legitimate only if you know why it happened (a one-time disk spike), and say so; otherwise it is the tail the users feel.
- Averages across different scales (fps and ms) reverse order; compare in the same unit.
- Rounding display: do not show 4 decimals of a number with a +-20% error.

## Related
- [[math-probability-and-expected-value]] — variance, simulating odds
- [[responsiveness-and-latency]] — latency thresholds and percentile reporting
- [[game-feel]] — how to read playtest feedback
- [[game-metrics-that-matter]] — what retention numbers mean
- [[playtesting-for-indies]] — getting signal from a handful of testers
- [[eng-measure-first-performance]] — the measure-first workflow percentiles feed

## Sources
- Nielsen Norman Group, Response times: the 3 important limits (0.1 s, 1 s, 10 s): https://www.nngroup.com/articles/response-times-3-important-limits/ (checked 2026-12-03)
- Wilson interval, mean/median/percentile numbers, and the A/B sample-size formula were computed locally in Python and node 2026-12-03. The two-proportion sample-size formula, rule of three, and "~5 users find most usability problems" are standard results quoted from general knowledge, not fetched.
