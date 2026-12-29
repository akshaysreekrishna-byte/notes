---
title: "Multi-Core Processor Architectures and GPUs"
description: "Why single-core scaling stalled, how multi-core CPUs and GPUs achieve parallelism, Amdahl's law speedup, and key CPU versus GPU trade-offs."
---

Raising the clock frequency of one core once yielded steady gains, while [pipeline processing](../../unit-3/pipeline-processing/) pushed instruction throughput further. Physical limits ended that trend in the mid-2000s, shifting design toward multi-core CPUs and Graphics Processing Units (GPUs) on one die.

:::note[Definition]
A **multi-core processor** integrates two or more independent execution cores on a single integrated-circuit chip, enabling true Thread-Level Parallelism (TLP). A **GPU** is a throughput-oriented processor built around thousands of lightweight execution units governed by the Single Instruction, Multiple Threads (SIMT) model.
:::

## Why single-core scaling hit a wall

Chip designers could not sustain higher single-core performance because three hardware and software bottlenecks compounded together.

- **Power wall:** Dynamic power scales as $P = C V^2 f$ (capacitance $C$, voltage $V$, frequency $f$). Once voltage scaling stalled due to leakage current, raising $f$ produced unsustainable heat density.
- **Memory wall:** Processor speeds outpaced DRAM access speeds, leaving cores stalled for hundreds of cycles waiting on off-chip fetches.
- **ILP limits:** Data dependencies and unpredictable branches gave hardware schedulers diminishing returns when extracting parallel instructions from one thread.

Placing multiple simpler cores on one die bypassed these limits: lower clock rates keep power within thermal envelopes while running independent threads concurrently.

## Multi-core processor architecture

A multi-core CPU connects separate cores through an on-chip interconnect and a tiered [cache memory](../../unit-3/cache-memory/) hierarchy to hide main memory latency.

```mermaid
flowchart TD
    subgraph Chip["Multi-Core CPU Die"]
        C1["Core 0 + L1"] --> L2A["Private L2"]
        C2["Core 1 + L1"] --> L2B["Private L2"]
        L2A --> L3["Shared L3 Cache"]
        L2B --> L3
    end
    L3 --> MEM["Main Memory (DRAM)"]
```

- **Symmetric vs. asymmetric cores:** Symmetric cores are identical and simplify scheduling. Asymmetric designs pair high-performance cores for heavy tasks with power-efficient cores for background work.
- **Private vs. shared caches:** Private L1 (and often L2) caches deliver low latency, while a shared L3 cache reduces off-chip fetches and speeds inter-core sharing.
- **Cache coherence:** Hardware protocols (such as MESI: Modified, Exclusive, Shared, Invalid) invalidate or update stale cached copies so every core sees consistent memory.
- **Simultaneous Multithreading (SMT):** SMT duplicates architectural register state inside one core to issue instructions from multiple hardware threads per cycle, hiding cache-miss stalls.

## Amdahl's law and parallel speedup

Adding cores accelerates only the parallelizable fraction of a program. If $p$ is the fraction that can run in parallel and $(1 - p)$ is the strictly serial fraction, the theoretical speedup $S(N)$ on $N$ identical cores is given by Amdahl's law:

$$
S(N) = \frac{1}{(1 - p) + \frac{p}{N}}
$$

### Worked example: four-core vs. sixteen-core speedup

A workload is 80% parallelizable ($p = 0.80$) and 20% serial ($1 - p = 0.20$). Find the speedup on 4 cores, on 16 cores, and the upper bound as $N \to \infty$.

**Step 1.** Substitute $N = 4$ into Amdahl's law:

$$
S(4) = \frac{1}{0.20 + \frac{0.80}{4}} = \frac{1}{0.20 + 0.20} = 2.5
$$

**Step 2.** Substitute $N = 16$:

$$
S(16) = \frac{1}{0.20 + \frac{0.80}{16}} = \frac{1}{0.20 + 0.05} = 4.0
$$

**Step 3.** Take the limit as $N \to \infty$, where $p/N \to 0$:

$$
S(\infty) = \frac{1}{1 - p} = \frac{1}{0.20} = 5.0
$$

**Answer:** 4 cores yield $2.5\times$ speedup, 16 cores yield $4.0\times$, and even infinite cores cannot exceed $5.0\times$.

:::caution[Common mistake]
Assuming $N$ cores give $N\times$ speedup or confusing $p$ with the serial fraction. Even a small serial portion caps scaling sharply, and real systems run slower than Amdahl's ideal because of synchronization locks, cache coherence traffic, and memory contention.
:::

## GPU architecture and GPGPU

A GPU trades large caches and complex branch-prediction hardware for sheer arithmetic density, packing thousands of lightweight cores to maximize total throughput on data-parallel workloads.

- **SIMT model:** Under Single Instruction, Multiple Threads, a single instruction unit dispatches the same operation across many threads operating on different data elements in parallel.
- **Streaming Multiprocessors (SMs):** GPUs organize cores into identical SMs (or compute units), each containing dozens of arithmetic units, local registers, fast shared memory, and warp schedulers.
- **Warps and threads:** An SM executes threads in lockstep groups called warps (32 threads on NVIDIA GPUs). When one warp stalls on memory, the scheduler switches to a ready warp in zero cycles, hiding latency through occupancy.
- **High memory bandwidth:** Wide memory buses and specialized DRAM (GDDR6 or HBM) sustain far higher gigabytes per second than CPU channels.
- **GPGPU applications:** Frameworks like CUDA and OpenCL offload matrix math, deep-learning training, physics simulations, and image processing from the CPU.

## Multi-core CPU vs. GPU comparison

CPUs and GPUs complement each other in modern systems, with the CPU managing sequential control logic while the GPU crunches bulk parallel data.

| Feature | Multi-core CPU | GPU |
|---|---|---|
| Primary goal | Low latency per thread | High aggregate throughput |
| Core count | Few (4 to 64+ complex cores) | Thousands of lightweight cores |
| Control and cache | Large L1/L2/L3 caches, branch predictors | Minimal cache, hardware warp schedulers |
| Execution model | MIMD with optional SMT | SIMT across grouped warps |
| Memory bandwidth | Moderate (DDR5 channels) | Very high (GDDR6, HBM) |
| Branch handling | Fast out-of-order speculation | Divergence serializes warp paths |
| Typical workloads | OS scheduling, databases, compilers | Graphics, AI training, matrix math |
