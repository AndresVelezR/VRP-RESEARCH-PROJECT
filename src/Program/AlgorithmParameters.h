#ifndef ALGORITHMPARAMETERS_H
#define ALGORITHMPARAMETERS_H

// Structure that holds all the tunable parameters used in the HGS algorithm.
struct AlgorithmParameters {
	int nbGranular;			// Granular search parameter, limits the number of moves in the RI (Randomized Insertion) local search
	int mu;					// Minimum population size (used to maintain diversity)
	int lambda;				// Number of new solutions created before reaching max population (i.e., size of each generation)
	int nbElite;			// Number of elite individuals preserved between generations
	int nbClose;			// Number of closest individuals considered when computing diversity contribution (used in survivor selection)

	int nbIterPenaltyManagement;  // Number of iterations between penalty parameter updates
	double targetFeasible;	      // Desired proportion of feasible individuals in the population
	double penaltyDecrease;	      // Factor to decrease penalty values when feasible ratio is above target
	double penaltyIncrease;	      // Factor to increase penalty values when feasible ratio is below target

	int seed;				// Random seed used for reproducibility. Default value: 0
	int nbIter;				// Number of iterations without improvement before stopping or restarting (default: 20000)
	int nbIterTraces;       // Interval (in iterations) for printing trace information during execution
	double timeLimit;		// Time limit in seconds for stopping execution. 0 means unlimited
	int useSwapStar;		// Whether to use the SWAP* local search operator. Default: 1 (enabled), requires coordinate information
};

// Returns a struct with default values for all algorithm parameters (used in C/C++ interop)
#ifdef __cplusplus
extern "C"
#endif
struct AlgorithmParameters default_algorithm_parameters();

// Prints the values of the algorithm parameters to standard output (only in C++)
#ifdef __cplusplus
void print_algorithm_parameters(const AlgorithmParameters & ap);
#endif

#endif //ALGORITHMPARAMETERS_H