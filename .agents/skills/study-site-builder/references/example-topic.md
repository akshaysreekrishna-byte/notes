<!-- Example of the required depth and format. Match the depth, never copy the text. -->
---
title: "Deadlock"
description: "How deadlock arises, the four conditions and how to prevent it."
---

A process that needs something another process holds has to wait. Waiting is normal and usually short: the holder finishes, releases the resource and the waiter continues. A deadlock is the case where that release can never happen, because every process that could perform it is itself waiting. Nothing has crashed and no instruction is wrong, yet a whole group of processes stops making progress permanently.

:::note[Definition]
A set of processes is **deadlocked** when each process in the set is waiting for an event that only another process in the same set can cause.
:::
## How it happens
Consider two threads in a banking program. Each account has a **lock**, a token that only one thread can own at a time, so that two transfers cannot change a balance at once. Thread T1 moves money from account A to account B, so it locks A and then asks for B. At the same moment thread T2 moves money from B to A, so it locks B and then asks for A.

```c
/* Thread T1 */              /* Thread T2 */
lock(&A);                    lock(&B);
lock(&B);  /* waits */       lock(&A);  /* waits */
transfer(A, B);              transfer(B, A);
unlock(&B); unlock(&A);      unlock(&A); unlock(&B);
```
If T1 runs both of its lock calls before T2 starts, everything works. The trouble appears only when the scheduler switches threads between the first and second call. T1 then owns A and sleeps until B is free. T2 owns B and sleeps until A is free. The only thread able to free B is T2, which will not wake until T1 frees A, and T1 will not wake until T2 frees B. Because it depends on timing, this bug can pass many test runs and then appear in real use.

## The four necessary conditions
A deadlock can exist only if all four of the following hold at the same time. They are known as the Coffman conditions, and examiners usually expect all four by name with a reason for each.

- **Mutual exclusion:** at least one resource can be used by only one process at a time. If the resource could be shared, as a read-only file can, the second process would simply use it and never wait.
- **Hold and wait:** a process keeps what it already has while asking for more. If T1 had to give up A before asking for B, T2 could take A and finish.
- **No preemption:** a resource cannot be taken away by force and is released only voluntarily. If the system could take B from T2, T1 could proceed.
- **Circular wait:** there is a chain of processes in which each waits for a resource held by the next, and the last waits for the first. In the example the chain is T1 to T2 and back to T1.

The conditions are necessary, which means removing any one of them makes deadlock impossible. They are not always sufficient: when a resource type has several identical instances, a cycle of waiting may break on its own because a process outside the cycle returns an instance.

## Ways of handling it
Operating systems and programs choose among four strategies, which differ in when they act and what they cost.

| Strategy | When it acts | Method | Cost |
|---|---|---|---|
| Prevention | At design time | Rule out one of the four conditions | Resources are used less efficiently or programming is restricted |
| Avoidance | At each request | Grant only if the system stays in a safe state (Banker's algorithm) | Maximum needs must be declared in advance |
| Detection and recovery | After it occurs | Search for cycles, then stop or roll back a process | Work done by that process is lost |
| Ignoring it | Never | Leave it to the user to restart | Acceptable only if deadlock is rare |
In the banking program the cheapest cure is prevention by **lock ordering**. Give every account a number and require every thread to lock the lower number first. Both T1 and T2 now ask for A before B, so whichever gets A first also gets B, and the circular wait cannot form.

## How many instances guarantee safety
A frequent numerical question asks for the smallest number of identical resources that rules out deadlock. The idea is to imagine the worst possible distribution, where every process holds one unit less than it needs, and then add one more unit.

### Worked example: minimum number of tape drives

Three processes each need at most 4 tape drives. Find the minimum number of drives that guarantees no deadlock.

**Step 1.** In the worst case each process holds one fewer than its maximum: $4 - 1 = 3$ drives.

**Step 2.** Across three processes that is $3 \times 3 = 9$ drives. With exactly 9, all three can be stuck, each waiting for one more.

**Step 3.** A tenth drive must go to one of them. That process reaches 4, finishes and releases all 4, which lets the others finish.

**Answer:** $3 \times (4 - 1) + 1 = 10$ drives. In general, $n$ processes needing at most $k$ units each require $n(k-1) + 1$ units.

:::caution[Common mistake]
Calling deadlock and starvation the same thing. In starvation a process waits indefinitely because others are repeatedly chosen ahead of it, while the system as a whole keeps working. In deadlock no process in the set can ever move.
:::
