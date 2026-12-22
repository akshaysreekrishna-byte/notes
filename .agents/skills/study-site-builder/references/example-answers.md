<!-- Three examples of the required length and shape. Match the length and structure, never copy the text. -->

## Example 1: 2 marks, type definition
Question: Define deadlock.

A **deadlock** is a situation in which every process in a set is waiting for a resource held by another process in the same set, so none of them can ever continue. For example, if process P1 holds a printer and waits for a scanner while P2 holds the scanner and waits for the printer, both wait forever.

## Example 2: 5 marks, type compare
Question: Differentiate between deadlock and starvation.

Both leave a process waiting, but they differ in cause and in what happens to the rest of the system.

| Point | Deadlock | Starvation |
|---|---|---|
| Meaning | A set of processes wait for each other in a cycle | One process waits indefinitely while others are served |
| Cause | Mutual exclusion, hold and wait, no preemption and circular wait together | An unfair scheduling or allocation policy, such as always favouring high-priority processes |
| Other processes | All processes in the cycle are blocked | Other processes continue normally |
| Resolution | Needs prevention, avoidance or detection with recovery | Fixed by a fairer policy such as aging |
| Example | P1 and P2 each hold one lock and request the other's | A low-priority job never runs because high-priority jobs keep arriving |

In short, deadlock is a permanent standstill of a group, while starvation is the unfair treatment of one process. Aging, which raises a waiting process's priority over time, removes starvation but does nothing for a deadlock, because every process in a deadlock is already blocked for good. Examiners usually expect both the table and this closing contrast.

## Example 3: 10 marks, type explain
Question: Explain deadlock prevention techniques.

**Idea.** Deadlock needs four conditions to hold together: mutual exclusion, hold and wait, no preemption and circular wait. Prevention is a design-time approach that makes sure at least one of them can never be true, so a deadlock cannot occur.

**1. Breaking mutual exclusion.** Make resources shareable where possible. Read-only files can be opened by many processes at once, so nobody waits. Printers and write locks cannot be shared, because two processes writing at once would corrupt the output. This therefore works only for some resources, and for the rest the other techniques are needed.

**2. Breaking hold and wait.** A process must never wait while holding something. There are two protocols. In the first, a process requests all the resources it will need before it starts, and runs only when all are granted. In the second, a process may request more only after releasing everything it holds.

```mermaid
flowchart TD
  A["Process starts"] --> B["Request all resources at once"]
  B --> C{"All available?"}
  C -- "Yes" --> D["Allocate all and run"]
  D --> E["Release all at the end"]
  C -- "No" --> F["Wait, holding nothing"]
  F --> B
```

The drawback is low resource utilisation, because resources stay allocated long before they are used, and a process that needs a popular resource can starve.

**3. Breaking no preemption.** Allow the system to take resources away. If a process holding some resources requests one that is unavailable, all its current resources are released and it restarts later with its full request. Alternatively, a resource is taken from a waiting process and given to the requester. This suits resources whose state can be saved and restored, such as CPU registers and memory, but not printers or tape drives.

**4. Breaking circular wait.** Give every resource type a number and require each process to request resources only in increasing order. A cycle would need some process to request a lower-numbered resource while holding a higher one, which the rule forbids, so no chain of waiting processes can ever close into a loop. For example, if the printer is 2 and the scanner is 5, every process must request the printer first. This is the most practical technique, used in operating systems as lock ordering, though programmers must follow the order strictly. To see why it works, suppose P1 holds resource 2 and P2 holds resource 5. P2 may now request only resources above 5, and P1 may request only resources above 2, so P1 can ask for resource 5 and wait for P2, but P2 can never ask for anything P1 holds. The wait therefore runs in one direction only and cannot return to where it started.

**Summary.**

| Condition attacked | Technique | Main drawback |
|---|---|---|
| Mutual exclusion | Make resources shareable | Not possible for many resources |
| Hold and wait | Request everything at once | Low utilisation, starvation |
| No preemption | Take resources back | Only for savable resources |
| Circular wait | Resource ordering | Rigid order for programmers |

**Conclusion.** Prevention gives a guarantee that deadlock never occurs, but each technique costs efficiency, so systems usually combine ordered locking with avoidance or detection. In exam answers, always link each technique to the condition it breaks, since that is what the question tests.
