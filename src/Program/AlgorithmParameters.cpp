#include "AlgorithmParameters.h"
#include <iostream>

// This function returns a default-initialized AlgorithmParameters structure with predefined values.
extern "C"
struct AlgorithmParameters default_algorithm_parameters() {
	struct AlgorithmParameters ap{};

	ap.nbGranular = 50;           // Reduced from 100 to allow more iterations
    ap.mu = 25;                   // No changes
    ap.lambda = 80;               // Increased from 60 to allow more exploration
    ap.nbElite = 5;               // Reduced from 10 to promote more diversity
    ap.nbClose = 10;              // No changes

    ap.nbIterPenaltyManagement = 50; // No changes
    ap.targetFeasible = 0.4;      // Increased from 0.3 to aim for more feasible solutions
    ap.penaltyDecrease = 0.5;     // Increased from 0.3 to make penalty adjustments less aggressive
    ap.penaltyIncrease = 1.5;     // Reduced from 2.5 to make penalty adjustments less aggressive

    ap.seed = 0;                  // No changes
    ap.nbIter = 200000;           // No changes
    ap.nbIterTraces = 500;        // No changes
    ap.timeLimit = 110;           // No changes
    ap.useSwapStar = 1;           // No changes

	return ap;
}

// This function prints the current values of the algorithm parameters to the console.
void print_algorithm_parameters(const AlgorithmParameters & ap)
{
	std::cout << "=========== Algorithm Parameters =================" << std::endl;
	std::cout << "---- nbGranular              is set to " << ap.nbGranular << std::endl;
	std::cout << "---- mu                      is set to " << ap.mu << std::endl;
	std::cout << "---- lambda                  is set to " << ap.lambda << std::endl;
	std::cout << "---- nbElite                 is set to " << ap.nbElite << std::endl;
	std::cout << "---- nbClose                 is set to " << ap.nbClose << std::endl;
	std::cout << "---- nbIterPenaltyManagement is set to " << ap.nbIterPenaltyManagement << std::endl;
	std::cout << "---- targetFeasible          is set to " << ap.targetFeasible << std::endl;
	std::cout << "---- penaltyDecrease         is set to " << ap.penaltyDecrease << std::endl;
	std::cout << "---- penaltyIncrease         is set to " << ap.penaltyIncrease << std::endl;
	std::cout << "---- seed                    is set to " << ap.seed << std::endl;
	std::cout << "---- nbIter                  is set to " << ap.nbIter << std::endl;
	std::cout << "---- nbIterTraces            is set to " << ap.nbIterTraces << std::endl;
	std::cout << "---- timeLimit               is set to " << ap.timeLimit << std::endl;
	std::cout << "---- useSwapStar             is set to " << ap.useSwapStar << std::endl;
	std::cout << "==================================================" << std::endl;
}