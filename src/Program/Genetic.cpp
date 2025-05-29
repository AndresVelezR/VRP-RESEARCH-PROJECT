#include "Genetic.h"

// Main loop of the Genetic Algorithm
void Genetic::run()
{
    // Generate the initial population
    population.generatePopulation();

    int nbIter;
    int nbIterNonProd = 1; // Counter for non-productive iterations (i.e., no improvement)

    if (params.verbose)
        std::cout << "----- STARTING GENETIC ALGORITHM" << std::endl;

    // Main loop: runs until time limit or iteration limit is reached
    for (nbIter = 0;
         (params.ap.timeLimit == 0 || (double)(clock() - params.startTime) / (double)CLOCKS_PER_SEC < params.ap.timeLimit) && nbIter <= params.ap.nbIter;
         nbIter++)
    {
        // Generate an offspring using Order Crossover (OX) from two selected parents
        crossoverOX(offspring, population.getBinaryTournament(), population.getBinaryTournament());

        // Run local search on the offspring
        localSearch.run(offspring, params.penaltyCapacity, params.penaltyDuration);

        // Attempt to add the offspring to the population and check if it's a new best
        bool isNewBest = population.addIndividual(offspring, true);

        // If offspring is infeasible, attempt a more aggressive local search
        if (!offspring.eval.isFeasible && params.ran() % 2 == 0)
        {
            localSearch.run(offspring, params.penaltyCapacity * 10., params.penaltyDuration * 10.);
            if (offspring.eval.isFeasible)
                isNewBest = (population.addIndividual(offspring, false) || isNewBest);
        }

        // Update non-productive iteration counter
        if (isNewBest)
            nbIterNonProd = 1;
        else
            nbIterNonProd++;

        // Manage penalties periodically
        if (nbIter % params.ap.nbIterPenaltyManagement == 0)
            population.managePenalties();

        // Print status periodically
        if (nbIter % params.ap.nbIterTraces == 0)
            population.printState(nbIter, nbIterNonProd);

        // Restart population if stagnation occurs
        if (nbIterNonProd >= maxIterNonProd &&
            (params.ap.timeLimit == 0 || (double)(clock() - params.startTime) / (double)CLOCKS_PER_SEC < params.ap.timeLimit - 5))
        {
            if (params.verbose)
                std::cout << "----- TRIGGERING POPULATION RESTART AFTER " << nbIterNonProd << " ITERATIONS WITHOUT IMPROVEMENT" << std::endl;

            population.restart();
            nbIterNonProd = 1;
        }
    }

    if (params.verbose)
        std::cout << "----- GENETIC ALGORITHM FINISHED AFTER " << nbIter << " ITERATIONS. TIME SPENT: "
                  << (double)(clock() - params.startTime) / (double)CLOCKS_PER_SEC << std::endl;

    // Perform final polishing on the best solution
    if (params.verbose)
        std::cout << "----- POLISHING BEST SOLUTION" << std::endl;
    const Individual *best = population.getBestFound();
    if (best != nullptr)
    {
        Individual polished(*best);

        if (params.ap.timeLimit == 0 ||
            (double)(clock() - params.startTime) / (double)CLOCKS_PER_SEC < params.ap.timeLimit - 5)
        {
            localSearch.run(polished, params.penaltyCapacity * 100., params.penaltyDuration * 100.);
            population.addIndividual(polished, true);

            if (params.verbose)
                std::cout << "----- POLISHED COST: " << polished.eval.penalizedCost << std::endl;
        }
    }
}

// Order Crossover (OX) implementation
void Genetic::crossoverOX(Individual &result, const Individual &parent1, const Individual &parent2)
{
    std::vector<bool> freqClient = std::vector<bool>(params.nbClients + 1, false); // Tracks included clients

    // Randomly select a crossover segment
    std::uniform_int_distribution<> distr(0, params.nbClients - 1);
    int start = distr(params.ran);
    int end = distr(params.ran);

    while (end == start)
        end = distr(params.ran); // Ensure distinct crossover points

    // Copy a slice from parent1
    int j = start;
    while (j % params.nbClients != (end + 1) % params.nbClients)
    {
        result.chromT[j % params.nbClients] = parent1.chromT[j % params.nbClients];
        freqClient[result.chromT[j % params.nbClients]] = true;
        j++;
    }

    // Fill the rest from parent2 in order
    for (int i = 1; i <= params.nbClients; i++)
    {
        int temp = parent2.chromT[(end + i) % params.nbClients];
        if (freqClient[temp] == false)
        {
            result.chromT[j % params.nbClients] = temp;
            j++;
        }
    }

    // Apply route splitting to decode the permutation into a feasible solution
    split.generalSplit(result, parent1.eval.nbRoutes);
}

// Constructor: initializes subcomponents and parameters
Genetic::Genetic(Params &params) : params(params),
                                   split(params),                                      // Route splitter
                                   localSearch(params),                                // Local search operator
                                   population(params, this->split, this->localSearch), // Population management
                                   offspring(params),                                  // Placeholder for newly generated individual
                                   maxIterNonProd(3000)                                // Max iterations without improvement before triggering restart
{
}
