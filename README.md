# CVRP Solver Benchmark

Solves the **Capacitated Vehicle Routing Problem** (one depot, 199 customers, fleet of up to 20 vehicles with fixed
capacity) with a **Hybrid Genetic Search** in C++17, seeded by classic constructive heuristics, plus a Python toolchain
to generate instances, run the solver and plot the routes.

![Routes found for the 199-customer instance](docs/cvrp-routes.png)

*Example run: 17 routes, total cost 10 953, found in 10 seconds on a laptop CPU.*

## What's inside

- **Hybrid Genetic Search (HGS)** with advanced diversity control and the SWAP\* neighbourhood, based on Vidal's HGS-CVRP.
- **Initial population seeds** (`src/Program/InitialSeeds.cpp`): Nearest Neighbor, Clarke & Wright savings and random
  keys, so the genetic search starts from good, diverse solutions.
- **Instance generator** (`generate_instance.py`): converts a raw coordinate list (`Coord.txt`) into a VRPLIB `.vrp` file.
- **Route visualisation** (`generate_chart.py`): overall map plus one subplot per vehicle.
- **Run manager** (`main.py`): menu to build, generate, solve and plot in one place.

## Quick start

Requirements: a C++17 compiler, CMake ≥ 3.15, Python 3 with `numpy` and `matplotlib`.

```bash
git clone https://github.com/AndresVelezR/cvrp-solver-benchmark.git
cd cvrp-solver-benchmark/src
pip install numpy matplotlib

python3 main.py          # 1 build · 2 generate instance · 3 solve · 4 charts
```

Or step by step:

```bash
mkdir -p build && cd build && cmake .. && make && cd ..
python3 generate_instance.py
./build/hgs_cvrp instance.vrp mySolution.sol -veh 20 -t 10 -seed 1
python3 generate_chart.py   # writes cvrp_routes.png and cvrp_routes_by_vehicle.png
```

Useful solver flags: `-t <seconds>` time limit, `-veh <n>` fleet size, `-seed <n>` reproducible runs.

## Input format

- `Coord.txt`: one `x y` pair per line, depot first.
- `Dist.txt`: full distance matrix (kept for reference; the solver computes Euclidean distances from the coordinates).
- Any standard VRPLIB `.vrp` file also works with `hgs_cvrp`.

## Background

The project started as a comparison of CVRP strategies for speed and solution quality: this HGS setup, Nearest
Neighbor + 2-opt, and Google OR-Tools with Guided Local Search. This repository keeps the HGS pipeline; the other two
implementations are not included.

## Credits

Solver core: [HGS-CVRP](https://github.com/vidalt/HGS-CVRP) by Thibaut Vidal (MIT, see `THIRD_PARTY_NOTICES.md`).
Built with Samuel Ariza.
