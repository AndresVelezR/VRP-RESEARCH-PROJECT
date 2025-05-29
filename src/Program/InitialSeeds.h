#ifndef INITIAL_SEEDS_H
#define INITIAL_SEEDS_H

#include "Individual.h"
#include "Params.h"

// Generates an initial individual using the Clarke & Wright savings heuristic.
// This method builds a solution based on savings from merging routes.
Individual ClarkeWrightSeed(Params &params);

// Generates an initial individual using the Nearest Neighbor heuristic.
// This method builds a solution by iteratively visiting the closest unvisited customer.
Individual NearestNeighborSeed(Params &params);

// Generates an initial individual using Random Keys representation.
// This method builds a randomized solution that respects the problem constraints.
Individual RandomKeySeed(Params &params);

#endif