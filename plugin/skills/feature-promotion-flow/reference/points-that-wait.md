# Points that wait on a person

Wherever the method says a step waits on the maintainer's or the product owner's word, that point is a step set to a person or to an agent. The maintainer sets each in the project's settings. A new project starts with each set to the person the method names.

- **Set to a person,** the work waits for that person's word.
- **Set to an agent,** the agent decides by what the table gives for that point, and its decision is recorded as the agent's, with what it rested on, never as the person's.

Changing a point holds what arrives next, and does not pull back what already passed.

| Point | Set to an agent: what it goes by |
| --- | --- |
| Opening the first release | Never set to an agent. Only the maintainer's word opens it. |
| Confirming a hotfix | Can this fault in released work wait for the next release? If it can, it goes into the backlog; if not, it is a hotfix, which still meets the points on its way to `main`. |
| Agreeing a story an agent wrote, before `stage` | Do this story and its scenarios do what was asked, and nothing that was not? If not, it goes back to refinement with the agent's reason. |
| Approving a plan | The plan reviewer's acceptance, which the agent may take as its approval. |
| Accepting a risk | Never set to an agent. The risk is fixed, as rework, unless the maintainer accepts it. |
| A feature below the bar | Never set to an agent. It is not eligible, and waits until it meets the bar, unless the maintainer puts it on the list. |
| Confirming the recommended release list | The recommended list. |
| Confirming the list and the version | Every eligible feature on the list ships; the version moves by its minor part if any feature is new, otherwise its patch part. |
| A step that deploys or touches real data | The project's recorded rule for that step. |
| Answering what QA observed that fails no scenario | Does it show the release does something a decision, use case or scenario says it must not? If so, it is a failure; if not, it is released and put in the backlog. |
| The word to promote | The suite's run passed, every scenario has a result and none failed, QA's report is recorded, and the points before it are passed. |

An agent at one of these points never does more than the maintainer could.

Drawn from Lucidex Group's development standards, as they stood on December 22, 2026.
