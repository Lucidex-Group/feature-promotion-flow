# Points that wait on a person

Wherever the method says a step waits on the maintainer's or the product owner's word, that point is a gate. Each gate is on unless the maintainer has switched it off in the project's settings.

- **On,** the work waits for the answer.
- **Off,** it passes by the gate's off rule: a fixed rule, or a judge's typed question with its answer. A judge is an agent asked that one question, given what it needs to answer it.

Every passing is recorded with what decided it: the person, the rule, or the judge with its question and answer. A new project starts with every gate on. Turning a gate off lets what waits at it pass; turning one on holds what arrives next, and does not pull back what already passed.

| Point | Off: what decides |
| --- | --- |
| Opening the first release | Refuses: it has no switch. Only the maintainer's word opens it. |
| Confirming a hotfix | A judge: can this fault in released work wait for the next release? If it can, it goes into the backlog; if not, it is a hotfix, which still meets the gates on its way to `main`. |
| Agreeing a story an agent wrote, before `stage` | A judge: do this story and its scenarios do what was asked, and nothing that was not? If not, it goes back to refinement with the judge's reason. |
| Approving a plan | The plan reviewer's acceptance stands as approval. |
| Accepting a risk | Refuses: the risk is fixed, as rework. Nothing but the maintainer accepts a risk. |
| A feature below the bar | Refuses: it is not eligible, and waits until it meets the bar. Nothing but the maintainer puts it on the list. |
| Confirming the recommended release list | The recommended list stands. |
| Confirming the list and the version | Every eligible feature on the list ships; the version moves by its minor part if any feature is new, otherwise its patch part. |
| A step that deploys or touches real data | The project's recorded rule for that step. |
| Answering what QA observed that fails no scenario | A judge: does it show the release does something a decision, use case or scenario says it must not? If so, it is a failure; if not, it is released and put in the backlog. |
| The word to promote | The suite's run passed, every scenario has a result and none failed, QA's report is recorded, and the gates before it are passed. |

An off gate never does more than the maintainer could, and the two that settle what only the maintainer can accept refuse rather than accept.

Drawn from Lucidex Group's development standards, as they stood on December 3, 2026.
