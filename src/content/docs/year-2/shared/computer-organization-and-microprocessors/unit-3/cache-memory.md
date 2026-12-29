---
title: "Memory Hierarchy and Cache Memory"
description: "Memory hierarchy, locality, AMAT, cache mapping techniques with bit-field calculations, and write/replacement policies."
---

Processors execute instructions far faster than DRAM main memory can supply them. Making all memory as fast as CPU registers is too expensive, while large cheap storage is too slow for every fetch. Computers solve this trade-off with a **memory hierarchy** that places a small, fast **cache memory** between the CPU and main memory.

:::note[Definition]
**Cache memory** is a small, high-speed SRAM buffer between the CPU and main memory holding copies of frequently used instructions and data blocks to cut average access time.
:::

## Memory hierarchy and locality of reference

Moving down the hierarchy increases capacity and lowers cost per bit, while access time rises sharply. Operating systems extend main memory further with disk-backed [virtual memory](../virtual-memory-and-mmh/).

| Level | Technology | Capacity | Access speed |
|---|---|---|---|
| Registers | CPU flip-flops | Bytes to KB | Fastest (sub-ns) |
| Cache (L1–L3) | SRAM | KB to tens of MB | 1–20 ns |
| Main memory | DRAM | GB | 50–100 ns |
| Auxiliary storage | SSD / HDD / tape | Hundreds of GB–TB | Slowest (µs–ms) |

A small cache captures most CPU requests because programs exhibit **locality of reference**:

- **Temporal locality:** a recently accessed item is likely to be accessed again soon, as in loop bodies and counters. Retaining it in cache avoids repeated DRAM reads.
- **Spatial locality:** nearby addresses are likely to be accessed soon after a given address, as in sequential fetches and array scans. Cache therefore fetches an entire **block** (or **line**) on every miss.

## Cache performance and AMAT

The CPU checks cache first on every request. A **hit** serves the word in hit time $T_c$; a **miss** fetches the block from main memory, adding **miss penalty** $P_m$.

With **hit ratio** $h$ and miss ratio $1 - h$, sequential (look-through) **average memory access time (AMAT)** is:

$$
\text{AMAT} = T_c + (1 - h) \times P_m
$$

```mermaid
flowchart LR
  CPU["CPU address"] --> Check(["Tag match?"])
  Check -- "Hit" --> Hit["Return word ($$T_c$$)"]
  Check -- "Miss" --> Fetch["Fetch block ($$+P_m$$)"]
  Fetch --> Place["Update cache"]
```

### Worked example: AMAT and speedup

Given hit time $T_c = 10\text{ ns}$, hit ratio $h = 0.95$, and miss penalty $P_m = 100\text{ ns}$, find AMAT and speedup over direct $100\text{ ns}$ main memory access.

**Step 1.** Miss ratio is $1 - 0.95 = 0.05$.

**Step 2.** Substitute into the formula:

$$
\text{AMAT} = 10 + 0.05 \times 100 = 15\text{ ns}
$$

**Answer:** AMAT is $15\text{ ns}$, a speedup of $100 / 15 \approx 6.67\times$.

:::caution[Common mistake]
Check how $T_m$ is defined: use $T_c + (1 - h)P_m$ when $P_m$ is the extra miss penalty, but use $hT_c + (1 - h)T_m$ if cache and memory are checked in parallel with total miss time $T_m$.
:::

## Cache mapping techniques

A **mapping function** defines where each main memory block sits in cache and splits the physical address into **tag**, **index**, and **offset** fields. Each line also holds a **valid bit**.

| Technique | Placement | Comparators | Cost | Conflict misses |
|---|---|---|---|---|
| Direct | Line $j \bmod N$ | $1$ | Lowest | High |
| Associative | Any line | $N$ (CAM) | Highest | None |
| $k$-way set-assoc. | Set $j \bmod S$ | $k$ | Moderate | Low |

### Worked example: bit-field calculations

For a **byte-addressable** $64\text{ KB}$ ($2^{16}\text{ B}$) memory, $4\text{ KB}$ ($2^{12}\text{ B}$) cache, and $16\text{ B}$ ($2^4\text{ B}$) blocks: address width is $16$ bits, offset is $\log_2(16) = 4$ bits, and there are $4\text{ KB}/16\text{ B} = 256 = 2^8$ cache lines.

- **Direct:** block $j$ maps to line $j \bmod 256$, giving an $8$-bit index and $16 - 8 - 4 = 4$-bit tag (**4 | 8 | 4**).
- **Associative:** any block fits any line ($0$ index bits), giving a $16 - 4 = 12$-bit tag (**12 | 4**).
- **4-way set-associative:** $S = 256/4 = 64 = 2^6$ sets give a $6$-bit set index and $16 - 6 - 4 = 6$-bit tag (**6 | 6 | 4**).

For **word-addressable** memory, compute address bits from total words and offset bits from words per block.

## Writing and replacement policies

CPU writes require a **write policy** to maintain consistency between cache and main memory:

- **Write-through:** updates both cache and main memory on every write. Memory stays consistent, but frequent writes increase bus traffic unless buffered.
- **Write-back:** updates only cache and sets a **dirty bit** to `1`; memory updates only when that line is evicted, reducing bus traffic at the cost of extra tracking hardware.

When a set (or associative cache) is full on a miss, a **replacement policy** chooses a victim line. Direct mapping needs none because each block has one slot.

- **LRU (Least Recently Used):** evicts the line unused longest. It matches temporal locality best, though tracking recency grows costly for large $k$.
- **FIFO (First-In, First-Out):** evicts the oldest loaded line regardless of hits. Simple to implement with a pointer, but may discard an active block.
- **Random:** evicts a randomly chosen line with minimal hardware and near-LRU hit rates in large caches.
