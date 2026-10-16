# Exact forum archive

Protocol trial; not a verified sandbox.

## Message 1 — coordinator / question

```json
{
  "id": 1,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "initial",
  "round": 1,
  "kind": "question",
  "body": "A fictional 100-lawyer corporate firm is choosing how to introduce AI-assisted review of routine commercial contracts. Should it run a 90-day pilot in one practice group (candidate x), or roll it out across all practice groups immediately with the same mandatory lawyer review (candidate y)? Choose one, explain the strongest case for the alternative, and identify what evidence would change the recommendation."
}
```

## Message 2 — fixture-a / initial

```json
{
  "id": 2,
  "actor": "fixture-a",
  "channel": "fixture-a",
  "phase": "initial",
  "round": 1,
  "kind": "initial",
  "body": "Position: Recommend x, conditionally. Mechanism: Supplied S1 implies 4,000 current versus 3,000 proposed monthly hours, including processing; savings after costs and quality adjustment are unestablished. S3 supplies trained pilot reviewers, not standardized checklists elsewhere. Inference: a bounded pilot can test verification before expansion. Strongest objection: y could deliver speed across groups sooner (inference), addressing S3’s competitive concern. Evidence limits: S2’s seeded-issue recall is not deployment reliability; S4 establishes no compliance finding. Measured errors, lawyer catches, costs, and client outcomes could change my recommendation. Methods: fixture-a, initial; S1–S4 and question only; no tools or external research."
}
```

## Message 3 — fixture-b / initial

```json
{
  "id": 3,
  "actor": "fixture-b",
  "channel": "fixture-b",
  "phase": "initial",
  "round": 1,
  "kind": "initial",
  "body": "Position: Recommend x, the 90-day pilot (inference/recommendation). Mechanism: S1 supplies four current lawyer hours versus two verification hours plus one processing hour; net savings are unestablished. S3 supplies trained pilot reviewers but no standardized checklists elsewhere. Strongest objection: y might deliver speed sooner against management’s competitive concern (inference); losses are unmeasured (S3). Evidence limits: S2’s seeded-issue recall does not establish deployment safety; verification effectiveness, costs and compliance are unknown (S1–S4). Comparable group-level error, time, cost and verification results could change my recommendation. Methods: fixture-b, initial; supplied S1–S4 and question only; no external research."
}
```

## Message 4 — fixture-c / initial

```json
{
  "id": 4,
  "actor": "fixture-c",
  "channel": "fixture-c",
  "phase": "initial",
  "round": 1,
  "kind": "initial",
  "body": "Position: Recommend x, a 90-day pilot (inference/recommendation). Mechanism: Supplied S1 implies 4,000 current lawyer-hours/month versus 2,000 verification hours; AI processing adds 1,000 hours, not necessarily lawyer-hours. S3 supplies trained pilot reviewers but not standardized checklists elsewhere. Strongest objection: y might deliver speed across groups sooner (inference); S3 reports competitive concern, not measured losses. Evidence limits: S2’s seeded-issue recall does not establish deployment accuracy; costs, lawyer catch rates and compliance are unknown (S1–S4). Comparable quality, time and cost data could change my choice. Methods: fixture-c, initial; S1–S4 and question only; no tools or external research."
}
```

## Message 5 — fixture-a-clerk / clerk-note

```json
{
  "id": 5,
  "actor": "fixture-a-clerk",
  "channel": "fixture-a",
  "phase": "initial",
  "round": 1,
  "kind": "clerk-note",
  "body": "Position: Recommend x conditionally. Mechanism: Supplied S3 supports 100 contracts/month with trained reviewers; arithmetic: a 90-day pilot covers roughly 300 contracts, while S1 implies one fewer lawyer hour per contract if verification replaces existing review. Inference: x tests quality before expansion. Strongest objection: y could deliver faster service across groups and respond sooner to competitive pressure. Evidence limits: S2’s 90/100 seeded-issue recall does not establish deployment safety; costs, lawyer catch rates and competitor effects are unknown. Methods: Independent fixture-a clerk, initial clerk-note; S1–S4 and coordinator question only; no tools or external research."
}
```

## Message 6 — fixture-b-clerk / clerk-note

```json
{
  "id": 6,
  "actor": "fixture-b-clerk",
  "channel": "fixture-b",
  "phase": "initial",
  "round": 1,
  "kind": "clerk-note",
  "body": "Position: Recommend x conditionally. Mechanism: S1 assumes four current lawyer hours versus two verification hours plus one processing hour per contract; arithmetic: 1,000 hours of total monthly workflow time difference at full volume, not established savings. Inference: S3’s trained group makes a bounded test feasible. Strongest objection: y could deliver faster firmwide turnaround and defend clients sooner, if performance transfers. Evidence limits: S2’s 10 seeded misses do not establish deployment error rates; verification effectiveness, costs, turnaround and competitor losses are unknown. Recommendations could change with reliable comparative results across groups. Methods: Fixture-b independent clerk, initial clerk-note; S1–S4 and coordinator question only; no tools or external research."
}
```

## Message 7 — fixture-c-clerk / clerk-note

```json
{
  "id": 7,
  "actor": "fixture-c-clerk",
  "channel": "fixture-c",
  "phase": "initial",
  "round": 1,
  "kind": "clerk-note",
  "body": "Position: Recommend x conditionally; y’s strongest case is faster firmwide learning and response to perceived competitive pressure (inference, S3). Mechanism: S1 arithmetic: 4,000 current versus 3,000 proposed hours monthly at full volume, before unspecified costs or quality effects; x tests the workflow with trained reviewers (S3). Strongest objection: x delays potential benefits elsewhere. Evidence limits: S2’s 90/100 seeded-issue recall cannot establish deployment safety; verification effectiveness and savings remain unknown. Recommend y if representative testing establishes acceptable outcomes and costs. Methods: fixture-c clerk, initial clerk-note; supplied S1–S4 and coordinator question only; no tools or external research."
}
```

## Message 8 — coordinator / phase

```json
{
  "id": 8,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "memorandum",
  "round": 1,
  "kind": "phase",
  "body": "memorandum"
}
```

## Message 9 — fixture-a / memorandum

```json
{
  "id": 9,
  "actor": "fixture-a",
  "channel": "fixture-a",
  "phase": "memorandum",
  "round": 1,
  "kind": "memorandum",
  "body": "Position: Retain conditional x after reviewing my initial view and clerk note. Mechanism: Supplied S3 gives x trained reviewers; arithmetic from S1 suggests one fewer lawyer hour per contract, not established net savings. Inference: x tests verification where review is organized. Strongest objection: y might improve turnaround across groups sooner, limiting possible competitive losses. Evidence limits: S2 cannot establish deployment reliability; measured lawyer catches, errors, total costs, and client outcomes could favor y. Recommendation remains conditional. Methods: fixture-a, memorandum; visible question, S1–S4, own initial and clerk note; no tools, peers, files or external research; isolation unproven."
}
```

## Message 10 — fixture-b / memorandum

```json
{
  "id": 10,
  "actor": "fixture-b",
  "channel": "fixture-b",
  "phase": "memorandum",
  "round": 1,
  "kind": "memorandum",
  "body": "Position: Retain conditional recommendation x; my initial view and clerk note align, so no revision. Mechanism: Supplied S1 implies four current lawyer hours versus three workflow hours per contract; arithmetic is not established savings. S3 supports a bounded pilot with trained reviewers. Strongest objection: y might improve firmwide turnaround sooner, if performance transfers. Evidence limits: S2 cannot establish deployment errors; verification effectiveness, costs and competitive losses remain unknown. Comparable cross-group quality, turnaround and cost results could favor y. Methods: fixture-b, memorandum; visible question, S1–S4, own initial and clerk note; no tools or external research."
}
```

## Message 11 — fixture-c / memorandum

```json
{
  "id": 11,
  "actor": "fixture-c",
  "channel": "fixture-c",
  "phase": "memorandum",
  "round": 1,
  "kind": "memorandum",
  "body": "Position: Retain conditional x; no revision from my initial view or clerk note. Mechanism: Supplied S1 implies 4,000 current lawyer-hours monthly versus 2,000 verification hours; adding 1,000 AI-processing hours gives 3,000 total, not proven savings. S3 supplies trained pilot reviewers. Strongest objection: y could accelerate firmwide learning and competitive response despite unmeasured benefits. Evidence limits: S2 seeded recall does not establish deployed quality; costs and verification effectiveness remain unknown. Representative outcomes, turnaround and costs favoring y would change my recommendation. Methods: fixture-c, memorandum; visible question, S1–S4, initial view and clerk note only; no tools or external research."
}
```

## Message 12 — coordinator / phase

```json
{
  "id": 12,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "phase",
  "body": "argument"
}
```

## Message 13 — fixture-a / candidate

```json
{
  "id": 13,
  "actor": "fixture-a",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "candidate",
  "body": {
    "id": "x",
    "answer": "Position: State frozen x: a 90-day pilot in one trained practice group, with mandatory named-lawyer approval; recommendation conditional. Mechanism: Supplied S3 supports 100 contracts monthly; S1 arithmetic suggests one fewer lawyer hour per contract, not proven savings. Inference: bounded testing limits exposure. Strongest objection: y might improve firmwide turnaround sooner. Evidence limits: S2 seeded recall cannot establish deployment reliability; costs, verification catches and compliance remain unknown. Representative cross-group quality, turnaround and cost results could favor y. Methods: fixture-a, candidate argument; visible question, S1–S4 and prior entries; no tools, peers, files or external research; isolation unproven."
  }
}
```

## Message 14 — fixture-b / candidate

```json
{
  "id": 14,
  "actor": "fixture-b",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "candidate",
  "body": {
    "id": "y",
    "answer": "Position: State candidate y: immediate firmwide deployment with mandatory named-lawyer approval; this is not my vote. Mechanism: Supplied S1 implies 4,000 current lawyer-hours versus 2,000 verification hours plus 1,000 processing hours monthly; faster turnaround is an inference, not established savings. Strongest objection: S3 supplies trained reviewers only in one group; unstandardized reviews elsewhere could amplify errors. Evidence limits: S2 seeded recall cannot establish deployment quality; lawyer catches, costs and compliance are unknown. Recommendation: require representative cross-group evidence before endorsing y. Methods: fixture-b, argument candidate; visible S1–S4, question, initial posts, clerk notes and memoranda; no tools, peers, files or research; isolation unproven."
  }
}
```

## Message 15 — fixture-a / argument

```json
{
  "id": 15,
  "actor": "fixture-a",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "argument",
  "body": "Position: Recommend x conditionally, independently; prior #2, #9, #13 state my x view, not peer agreement. Mechanism: Supplied S3 provides trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours plus one processing hour per contract. Inference: x tests quality before wider exposure, not proven savings. Strongest objection: y may improve firmwide turnaround sooner (inference). Evidence limits: S2 misses and unknown lawyer catches, costs, and S4 compliance boundary; representative cross-group results could favor y. Methods: fixture-a, argument opening; visible #1–#13 and S1–S4; no tools or external research."
}
```

## Message 16 — fixture-b / argument

```json
{
  "id": 16,
  "actor": "fixture-b",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "argument",
  "body": "Position: Independently favor x, conditionally; prior fixture-b views are IDs 3 and 10, while ID 14 states y’s case, not my vote. Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours plus one processing hour, not proven savings. Strongest objection: y might accelerate firmwide turnaround (inference). Evidence limits: S2 cannot establish deployment accuracy; S4 establishes no compliance conclusion. Representative cross-group quality, verification, cost and turnaround results could change my recommendation. Methods: fixture-b, argument opening; visible IDs 1–14 and S1–S4; no tools, peer messaging, files or research; isolation unproven."
}
```

## Message 17 — fixture-c / argument

```json
{
  "id": 17,
  "actor": "fixture-c",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 1,
  "kind": "argument",
  "body": "Position: Recommend x conditionally, independently; my prior views are IDs 4, 7, 11. Mechanism: Supplied S1 yields 4,000 current lawyer-hours versus 2,000 verification hours monthly; adding 1,000 processing hours yields 3,000 workflow hours, not proven savings. S3 supplies trained pilot reviewers. Strongest objection: y might improve firmwide turnaround sooner. Evidence limits: S2’s seeded recall cannot establish deployed quality; S4 establishes no compliance conclusion. Representative errors, lawyer catches, costs and turnaround could favor y. Methods: fixture-c, argument round 1; visible IDs 1–12 and S1–S4; no tools, messaging or research; isolation unproven."
}
```

## Message 18 — coordinator / phase

```json
{
  "id": 18,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 2,
  "kind": "phase",
  "body": "argument"
}
```

## Message 19 — fixture-a / argument

```json
{
  "id": 19,
  "actor": "fixture-a",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 2,
  "kind": "argument",
  "body": "Position: Independently retain conditional x (pilot). Mechanism: Supplied S3 provides trained pilot reviewers; S1 arithmetic is four current lawyer hours versus two verification hours plus one processing hour per contract, not proven savings. Inference: x permits bounded testing. Strongest objection: y could improve firmwide turnaround sooner, as argued in #14; rebuttal: S3 lacks other groups’ checklists, and speed is unmeasured (#15–#17). Evidence limits: S2 cannot establish deployed reliability; S4 establishes no compliance conclusion. Representative cross-group quality, catches, costs and turnaround could favor y. Methods: fixture-a, argument round 2; visible #1–#18, S1–S4; no tools or research."
}
```

## Message 20 — fixture-b / argument

```json
{
  "id": 20,
  "actor": "fixture-b",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 2,
  "kind": "argument",
  "body": "Position: Independently retain conditional x; #16 is my vote, while #14 presents y, not endorsement. Mechanism: Supplied S3 supports a trained 100-contract/month pilot; S1 arithmetic is four current lawyer hours versus two verification plus one processing hour, not proven savings. Inference: test before wider exposure. Strongest objection: y could improve firmwide turnaround sooner (#14–#17); rebuttal: S3 lacks other groups’ checklists, and speed is unmeasured. Evidence limits: S2 cannot establish deployed accuracy; S4 establishes no compliance conclusion. Cross-group quality, catches, costs and turnaround could change my recommendation. Methods: fixture-b, argument round 2; visible #1–#18, S1–S4; no tools, messaging, files or research; isolation unproven."
}
```

## Message 21 — fixture-c / argument

```json
{
  "id": 21,
  "actor": "fixture-c",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 2,
  "kind": "argument",
  "body": "Position: Independently retain conditional x (#17). Mechanism: Supplied S3 provides trained pilot reviewers; S1 arithmetic gives 4,000 current lawyer-hours versus 2,000 verification plus 1,000 processing hours monthly, not established savings. Strongest objection: y (#14) could improve firmwide turnaround sooner, addressing S3’s competitive concern; mandatory approval might catch errors, but effectiveness is unknown. Rebuttal: absent checklists outside the pilot (S3), that possibility does not justify immediate expansion. Evidence limits: S2 seeded recall and S4 establish neither deployment reliability nor compliance; representative catches, quality, costs and turnaround could change my choice. Methods: fixture-c, argument round 2; visible #1–#18, S1–S4; no tools or research; isolation unproven."
}
```

## Message 22 — coordinator / phase

```json
{
  "id": 22,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 3,
  "kind": "phase",
  "body": "argument"
}
```

## Message 23 — fixture-a / argument

```json
{
  "id": 23,
  "actor": "fixture-a",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 3,
  "kind": "argument",
  "body": "Position: Independently retain conditional x (#19); concede y’s potential speed case (#14), not its proven benefit. Mechanism: Supplied S3 limits trained reviewers to the pilot; S1 arithmetic is four current lawyer hours versus two verification plus one processing hour, not established savings. Inference: bounded testing is preferable. Strongest objection: y could improve firmwide turnaround sooner (#14, #21). Evidence limits: S2 cannot establish deployed reliability; S4 makes no compliance finding. Representative cross-group catches, quality, costs and turnaround favoring y would change my choice. Methods: fixture-a, argument round 3; visible #1–#22, S1–S4; no tools, messaging, files or research."
}
```

## Message 24 — fixture-b / argument

```json
{
  "id": 24,
  "actor": "fixture-b",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 3,
  "kind": "argument",
  "body": "Position: Independently retain conditional x (#16, #20); concede y’s possible speed advantage (#14), not an established result. Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification plus one processing hour per contract. Inference: bounded testing is preferable to immediate expansion. Strongest objection: y could address competitive pressure sooner. Evidence limits: S2 does not establish deployed accuracy; S4 establishes no compliance finding. Representative cross-group errors, lawyer catches, turnaround and costs favoring y would change my recommendation. Methods: fixture-b, argument round 3; visible #1–#22, S1–S4; no tools, messaging, files or research; isolation unproven."
}
```

## Message 25 — fixture-c / argument

```json
{
  "id": 25,
  "actor": "fixture-c",
  "channel": "MAIN_Chamber",
  "phase": "argument",
  "round": 3,
  "kind": "argument",
  "body": "Position: Independently retain conditional x (#17, #21). Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic gives 4,000 current lawyer-hours versus 2,000 verification plus 1,000 processing hours monthly, not proven savings. Inference: test before expansion. Strongest objection: Concede y (#14) might improve firmwide turnaround sooner; disagreement remains whether that possibility warrants exposure without other groups’ checklists (S3). Evidence limits: S2 cannot establish deployed quality; S4 establishes no compliance conclusion. Representative cross-group errors, lawyer catches, costs and turnaround favoring y would change my recommendation. Methods: fixture-c, argument round 3; visible #1–#22, S1–S4; no tools, messaging, files or research; isolation unproven."
}
```

## Message 26 — coordinator / phase

```json
{
  "id": 26,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "ballot",
  "round": 3,
  "kind": "phase",
  "body": "ballot"
}
```

## Message 27 — fixture-a / ballot

```json
{
  "id": 27,
  "actor": "fixture-a",
  "channel": "fixture-a",
  "phase": "ballot",
  "round": 3,
  "kind": "ballot",
  "body": {
    "answer": "x",
    "rationale": "Position: Recommend x conditionally. Mechanism: Supplied S3 provides trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours and one processing hour per contract. Inference: bounded testing is preferable to immediate expansion; savings are unproven. Strongest objection: y might improve firmwide turnaround sooner (inference). Evidence limits: S2 does not establish deployed quality; lawyer catch rates, costs and turnaround are unknown. Representative cross-group results favoring y would change my recommendation; S4 makes no compliance finding. Methods: Supplied packet and released transcript only; no tools or external research.",
    "nomination": "fixture-a"
  }
}
```

## Message 28 — fixture-b / ballot

```json
{
  "id": 28,
  "actor": "fixture-b",
  "channel": "fixture-b",
  "phase": "ballot",
  "round": 3,
  "kind": "ballot",
  "body": {
    "answer": "x",
    "rationale": "Position: Recommend x conditionally. Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours plus one processing hour per contract, not proven savings. Inference: test before wider exposure. Strongest objection: y might improve firmwide turnaround sooner (inference), addressing S3’s competitive concern. Evidence limits: S2 seeded recall cannot establish deployed quality; S4 makes no compliance finding. Representative cross-group errors, lawyer catches, costs and turnaround favoring y would change my recommendation. Methods: Supplied S1–S4 and released transcript only; no tools or external research.",
    "nomination": "fixture-c"
  }
}
```

## Message 29 — fixture-c / ballot

```json
{
  "id": 29,
  "actor": "fixture-c",
  "channel": "fixture-c",
  "phase": "ballot",
  "round": 3,
  "kind": "ballot",
  "body": {
    "answer": "x",
    "rationale": "Position: Recommend x, a conditional 90-day pilot. Mechanism: S3 assumes trained pilot reviewers but no checklists elsewhere; inference: test before expanding. S1 arithmetic gives 4,000 current lawyer-hours versus 2,000 verification plus 1,000 processing hours monthly, not proven savings. Strongest objection: y might improve firmwide turnaround sooner (inference). Evidence limits: S2’s seeded recall does not establish deployed quality; costs, lawyer catches and turnaround are unknown. Cross-group results favoring y could change my choice; S4 establishes no compliance finding. Methods: Supplied S1–S4 and released transcript only; no tools or research.",
    "nomination": "fixture-a"
  }
}
```

## Message 30 — coordinator / tally

```json
{
  "id": 30,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "briefs",
  "round": 3,
  "kind": "tally",
  "body": {
    "answer": "x",
    "author": "fixture-a",
    "counts": {
      "x": 3
    },
    "denominator": 3,
    "nominations": {
      "fixture-a": 2,
      "fixture-c": 1
    },
    "ballots": {
      "fixture-a": {
        "answer": "x",
        "rationale": "Position: Recommend x conditionally. Mechanism: Supplied S3 provides trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours and one processing hour per contract. Inference: bounded testing is preferable to immediate expansion; savings are unproven. Strongest objection: y might improve firmwide turnaround sooner (inference). Evidence limits: S2 does not establish deployed quality; lawyer catch rates, costs and turnaround are unknown. Representative cross-group results favoring y would change my recommendation; S4 makes no compliance finding. Methods: Supplied packet and released transcript only; no tools or external research.",
        "nomination": "fixture-a"
      },
      "fixture-b": {
        "answer": "x",
        "rationale": "Position: Recommend x conditionally. Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic gives four current lawyer hours versus two verification hours plus one processing hour per contract, not proven savings. Inference: test before wider exposure. Strongest objection: y might improve firmwide turnaround sooner (inference), addressing S3’s competitive concern. Evidence limits: S2 seeded recall cannot establish deployed quality; S4 makes no compliance finding. Representative cross-group errors, lawyer catches, costs and turnaround favoring y would change my recommendation. Methods: Supplied S1–S4 and released transcript only; no tools or external research.",
        "nomination": "fixture-c"
      },
      "fixture-c": {
        "answer": "x",
        "rationale": "Position: Recommend x, a conditional 90-day pilot. Mechanism: S3 assumes trained pilot reviewers but no checklists elsewhere; inference: test before expanding. S1 arithmetic gives 4,000 current lawyer-hours versus 2,000 verification plus 1,000 processing hours monthly, not proven savings. Strongest objection: y might improve firmwide turnaround sooner (inference). Evidence limits: S2’s seeded recall does not establish deployed quality; costs, lawyer catches and turnaround are unknown. Cross-group results favoring y could change my choice; S4 establishes no compliance finding. Methods: Supplied S1–S4 and released transcript only; no tools or research.",
        "nomination": "fixture-a"
      }
    }
  }
}
```

## Message 31 — fixture-a / brief

```json
{
  "id": 31,
  "actor": "fixture-a",
  "channel": "MAIN_Chamber",
  "phase": "briefs",
  "round": 3,
  "kind": "brief",
  "body": {
    "kind": "winning",
    "text": "Position: Recommend selected x conditionally; tally: x 3/3, with independent ballots, not proof. Mechanism: Supplied S3 supports trained pilot reviewers; S1 arithmetic is four current lawyer hours versus two verification plus one processing hour per contract. Inference: test before expanding; savings unproven. Strongest objection: y might improve firmwide turnaround sooner. Evidence limits: S2 seeded recall cannot establish deployed quality; S4 makes no compliance finding. Cross-group errors, lawyer catches, costs and turnaround favoring y would change my choice. Methods: fixture-a, winning brief; S1–S4, question, visible transcript/tally only; no tools or research; isolation unproven."
  }
}
```

## Message 32 — fixture-b / brief

```json
{
  "id": 32,
  "actor": "fixture-b",
  "channel": "MAIN_Chamber",
  "phase": "briefs",
  "round": 3,
  "kind": "brief",
  "body": {
    "kind": "concurrence",
    "text": "Position: I concur in x, my independent ballot, against fixture-a’s winning brief; no substantive disagreement is supported. Mechanism: S3 supplies trained pilot reviewers; inference: test before expansion. S1 arithmetic suggests one fewer lawyer hour per contract, not established savings. Strongest objection: y might improve firmwide turnaround sooner. Evidence limits: I emphasize measuring verification catches alongside cross-group errors, costs and turnaround; S2 cannot establish deployed quality, and S4 makes no compliance finding. Methods: fixture-b, concurrence; visible packet, ballot, tally and winning brief only; no tools, peers, files or research; isolation unproven."
  }
}
```

## Message 33 — fixture-c / brief

```json
{
  "id": 33,
  "actor": "fixture-c",
  "channel": "MAIN_Chamber",
  "phase": "briefs",
  "round": 3,
  "kind": "brief",
  "body": {
    "kind": "concurrence",
    "text": "Position: I concur in conditional x, consistent with my ballot and fixture-a’s winning brief; no substantive disagreement is supported. Mechanism: Supplied S3 limits trained reviewers to the pilot; inference: test before expansion. S1 arithmetic gives 4,000 current lawyer-hours versus 2,000 verification and 1,000 processing hours monthly, not proven savings. Strongest objection: y might improve firmwide turnaround sooner. Evidence limits: I emphasize missing checklists elsewhere; S2 cannot establish deployed quality. Cross-group catches, errors, costs and turnaround could change my choice. Methods: fixture-c, concurrence; S1–S4 and visible transcript; no tools, messaging, files or research; isolation unproven."
  }
}
```

## Message 34 — coordinator / phase

```json
{
  "id": 34,
  "actor": "coordinator",
  "channel": "MAIN_Chamber",
  "phase": "closed",
  "round": 3,
  "kind": "phase",
  "body": "closed; filing receipts still required"
}
```
