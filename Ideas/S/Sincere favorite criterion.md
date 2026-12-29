---
type: idea
words: 680
sources: 12
source: "https://en.wikipedia.org/w/index.php?oldid=1388152376"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-26
made: build.py
aliases:
  - "Sincere favorite criterion"
---

# Sincere favorite criterion

The **sincere favorite** or **no favorite-betrayal criterion** is a property of some voting systems that says voters should have no incentive to vote for someone else over their favorite. It protects voters from having to engage in lesser-evil voting or a strategy called "decapitation" (removing the "head" off a ballot).

Most rated voting systems satisfy the criterion while most ranked voting systems fail this criterion. Lesser-evil-voting is particularly prevalent in plurality-based voting systems like ranked choice voting (RCV), traditional runoffs, partisan primaries, and first-past-the-post. Lesser-evil voting is typically associated with center-squeeze in these systems.

Duverger's law says that systems vulnerable to this strategy will typically (though not always) develop two party-systems, as voters will abandon minor-party candidates to support stronger major-party candidates.

## Definition

A voting rule satisfies the sincere favorite criterion if there is never a need to "betray" a perfect candidate—i.e. if a voter will never achieve a worse result by honestly ranking their favorite candidate first.

## Arguments for

The Center for Election Science argues systems that violate the favorite betrayal criterion strongly incentivize voters to cast dishonest ballots, which can make voters feel unsatisfied or frustrated with the results despite having the opportunity to participate in the election.

Other commentators have argued that failing the favorite-betrayal criterion can increase the effectiveness of misinformation campaigns, by allowing major-party candidates to sow doubt as to whether voting honestly for one's favorite is actually the best strategy.

## Compliant methods

### Rated voting

Because rated voting methods are not affected by Arrow's theorem, they can be both spoilerproof (satisfy IIA) and ensure positive vote weights at the same time. Taken together, these properties imply that increasing the rating of a favorite candidate can never change the result, *except* by causing the favorite candidate to win; therefore, giving a favorite candidate the maximum level of support is always the optimal strategy.

Examples of systems that are both spoilerproof and monotonic include score voting, approval voting, and highest medians.

### Anti-plurality voting

Interpreted as a ranked voting method where every candidate but the last ranked gets one point, anti-plurality voting passes the sincere favorite criterion. Because there is no incentive to rank one's favorite last, and the method otherwise does not care where the favorite is ranked, the method passes.

Anti-plurality voting thus shows that the sincere favorite criterion is distinct from independence of irrelevant alternatives, and that ranked voting methods do not necessarily fail the criterion.

## Non-compliant methods

### Instant-runoff voting

This example shows that instant-runoff voting violates the favorite betrayal criterion. Assume there are four candidates: Amy, Bert, Cindy, and Dan. This election has 41 voters with the following preferences:

#### Sincere voting

Assuming all voters vote in a sincere way, Cindy is awarded only 5 first place votes and is eliminated first. Her votes are transferred to Bert. In the second round, Amy is eliminated with only 10 votes. Her votes are transferred to Bert as well. Finally, Bert has 21 votes and wins against Dan, who has 20 votes.

**Result**: **Bert** wins against Dan, after Cindy and Amy were eliminated.

#### Favorite betrayal

Now assume two of the voters who favor Amy (marked bold) realize the situation and insincerely vote for Cindy instead of Amy:

In this scenario, Cindy has 7 first place votes and so Bert is eliminated first with only 6 first place votes. His votes are transferred to Amy. In the second round, Cindy is eliminated with only 7 votes. Her votes are transferred to Amy as well. Finally, Amy has 21 votes and wins against Dan, who has 20 votes.

**Result**: **Amy** wins against Dan, after Bert and Cindy has been eliminated.

By listing Cindy ahead of their true favorite, Amy, the two insincere voters obtained a more preferred outcome (causing their favorite candidate to win). There was no way to achieve this without raising another candidate ahead of their sincere favorite. Thus, instant-runoff voting fails the favorite betrayal criterion.

## See also

- Comparison of electoral systems
- Electoral systems
- Vote splitting
- Independence of irrelevant alternatives
- Strategic voting

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- The Effect of Approval Balloting on Strategic Voting under Alternative Decision Rules: <https://www.cambridge.org/core/product/identifier/S0003055400194481/type/journal_article>
- How voters use grade scales in evaluative voting: <https://halshs.archives-ouvertes.fr/halshs-01618039/file/1729.pdf>
- STAR Voting, equality of voice, and voter satisfaction: considerations for voting method reform: <https://link.springer.com/article/10.1007/s10602-022-09389-3>
- Glossary of Methods for Electing Executive Officers, Sightline Institute: <https://www.sightline.org/2017/05/09/glossary-of-executive-officer-voting-systems/>
- Monotonicity of single-seat preferential election rules: <https://doi.org/10.1016/S0166-218X(96)00100-X>
- Paradoxes of Preferential Voting: <http://www.jstor.org/stable/2689808>
- How Do People Vote Under Instant Runoff Voting? An Experiment on Complexity and Voting Behavior: <https://www.ssrn.com/abstract=4602773>
- Making Democracy Count, Princeton University Press: <http://dx.doi.org/10.2307/jj.7492228>
- Top 5 Ways Plurality Voting Fails, Election Science: <https://electionscience.org/voting-methods/spoiler-effect-top-5-ways-plurality-voting-fails/>
- The Limits of Ranked-Choice Voting, Election Science: <https://electionscience.org/voting-methods/runoff-election-the-limits-of-ranked-choice-voting/>
- Voting Method Gameability, Equal Vote: <https://www.equal.vote/gaming_the_vote>
- Schulze: Questioning a Popular Ranked Voting System, Democracy Chronicles: <https://democracychronicles.org/schulze-questioning-a-popular-ranked-voting-system/>

---
Text from Wikipedia, "Sincere favorite criterion", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1388152376), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
