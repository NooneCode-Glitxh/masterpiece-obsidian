---
type: idea
words: 1011
sources: 5
source: "https://en.wikipedia.org/w/index.php?oldid=1330612313"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-01-01
made: build.py
aliases:
  - "Aumann's agreement theorem"
---

# Aumann's agreement theorem

**Aumann's agreement theorem** states that two Bayesian agents with the same prior beliefs cannot "agree to disagree" about the probability of an event if their individual beliefs are [[Common knowledge (logic)|common knowledge]]. In other words, if it is commonly known what each agent believes about some event, and both agents are rational and update their beliefs using Bayes' rule, then their updated (posterior) beliefs must be the same.

Informally, the theorem implies that rational individuals who start from the same assumptions and share all relevant information—even just by knowing each other's opinions—must eventually come to the same conclusions. If their differing beliefs about something are common knowledge, they must in fact agree.

The theorem was proved by Robert Aumann in his 1976 paper "Agreeing to Disagree", which also introduced the formal, set-theoretic definition of common knowledge.

## The theorem

The model of Aumann considers a finite set of states drawn according to a prior probability distribution , and two agents who initially share this prior belief. Agent 's knowledge is given by a partition of ; the interpretation is that when state is drawn, agent learns (only) that the state lies in , where .

Let denote the partition of that is the finest common coarsening of the separate agents' partitions .

Then, we say that an event is *common knowledge* at a state if , where .

Intuitively, this means not only that each agent is certain that occurred based on her observation , but that she knows that other agents are certain based on their own observations, and that other agents are certain she is certain, and so on; captures what observations agents must contemplate in order to consider all levels of this hierarchy.

Aumann is interested in the situation where agents have common knowledge of each other's posterior beliefs.

To this end, consider an event .

For each agent and observation , let denote 's posterior belief that event occurred, i.e., .

Let be the event that for each agent , we have for some fixed number .

In this model, Aumann's agreement theorem claims that if is common knowledge at some nonempty set of states, then all the numbers are the same. The proof is as follows. Let be a state where is common knowledge, and let . Fix an agent and consider all with ; for such we have . But is a union of such s because for each there is so that and it satisfies by definition of a coarsening. Since the agent is fixed, summing over all such , we have that .

Now, since is independent of the identity of the agent, it follows that all numbers must be equal.

The theorem is not true when agents know each other's posteriors, but these posteriors are not common knowledge.

For example, suppose the state is drawn uniformly from , and let the two agents have and . Consider event and state . Then, agent observes (only) that the state is in has a posterior belief that occurred, and knows that agent 's posterior belief that occurred is . On the other hand, observes , has a posterior of , and knows that 's posterior is . However, according to 's knowledge, it may be that thinks 's posterior could be or (namely, if had observed ). Hence, in accordance with the agreement theorem, these posteriors are not common knowledge.

## Extensions

Monderer and Samet relaxed the assumption of common knowledge and assumed instead common -belief of the posteriors of the agents. They gave an upper bound of the distance between the posteriors . This bound approaches 0 when approaches 1.

Ziv Hellman relaxed the assumption of a common prior and assumed instead that the agents have priors that are -close in a well defined metric. He showed that common knowledge of the posteriors in this case implies that they are -close. When goes to zero, Aumann's original theorem is recapitulated.

Nielsen extended the theorem to non-discrete models in which knowledge is described by -algebras rather than partitions.

Knowledge which is defined in terms of partitions has the property of *negative introspection*. That is, agents know that they do not know what they do not know. However, it is possible to show that it is impossible to agree to disagree even when knowledge does not have this property.

Halpern and Kets argued that players can agree to disagree in the presence of ambiguity, even if there is a common prior. However, allowing for ambiguity is more restrictive than assuming heterogeneous priors.

The impossibility of agreeing to disagree, in Aumann's theorem, is a necessary condition for the existence of a common prior. A stronger condition can be formulated in terms of bets. A *bet* is a set of random variables , one for each agent , such that (the idea being that no money is created or destroyed, only transferred, in these bets). The bet is *favorable* to agent in a state if the expected value of at is positive.

The impossibility of agreeing on the profitability of a bet is a stronger condition than the impossibility of agreeing to disagree, and moreover, it is a necessary and sufficient condition for the existence of a common prior.

## Dynamics

A *dialogue* between two agents is a dynamic process in which, in each stage, the agents tell each other their posteriors of a given event . Upon gaining this new information, each is updating their posterior of . Aumann suggested that such a process leads the agents to commonly know their posteriors, and hence, by the agreement theorem, the posteriors at the end of the process coincide. Geanakoplos and Polemarchakis proved it for dialogues in finite state spaces. Polemarchakis showed that any pair of finite sequences of the same length that end with the same number can be obtained as a dialogue. In contrast, Di Tillio and co-authors showed that infinite dialogues must satisfy certain restrictions on their variation. Scott Aaronson studied the complexity and rate of convergence of various types of dialogues with more than two agents.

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

- Agreeing to Disagree: <http://www.ma.huji.ac.il/~raumann/pdf/Agreeing%20to%20Disagree.pdf>
- Ignoring ignorance and agreeing to disagree: <http://www.kellogg.northwestern.edu/research/math/papers/749.pdf>
- Ambiguous Language and Consensus: <http://tuvalu.santafe.edu/~willemien.kets/ambiguity_2013-1027.pdf>
- Bayesian dialogs: <http://www.polemarchakis.org/u-bad.pdf>
- Archive for November, 2025 of Shtetl-Optimized / The Blog of Scott Aaronson: <https://scottaaronson.blog/?m=202511>

---
Text from Wikipedia, "Aumann's agreement theorem", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1330612313), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
