"""
Monty Hall problem: Monte Carlo simulation

A contestant picks one of three doors. One hides a Ferrari, the other two
hide goats. The host, who knows where the car is, opens another door with
a goat and offers a switch. In theory, always switching wins with probability 2/3

The program runs x experiments of x games each, always switching. For every experiment
it computes a 95% confidence interval (normal approximation) for the win probability.

Output, one value per line:
1. mean of the estimated win probabilities
2. mean lower bound of the confidence interval
3. mean upper bound of the confidence interval
4. share of intervals containing 2/3 (expected to be about 0.95)
"""


import random
import math

def main():
    # sims for the monty hall problem
    sims = 1000
    # sims for confidence interval
    repeats = 1000
    # mathematically correct probability
    real_probability = 2 / 3
    # confidence interval results
    confint_result = 0
    # lists for saving all the samples in each for loops
    estimates = []
    confintA = []
    confintY = []

    # for loop that calculates the probability p and calculates the confidence intervals
    for r in range(repeats):
        result = 0

        # for loop for the actual Monty Hall probability
        # note that we have for loop in a for loop O(sims * repeats)
        # for example 1000 repeats and 1000 sims are one million loops in total
        for i in range(sims):
            # selecting the door where the ferrari is (random)
            ferrari = random.randint(1, 3)
            # contestants first guess (random)
            first_guess = random.randint(1, 3)
            # if the first guess is not ferrari, and the contestant always switches the doors
            # they will win the game and result goes up by one. If they choose the ferrari
            # switching means losing and one is not added to the win counter
            # note that the game host knows where everything are and always reveals the door with a goat
            if first_guess != ferrari:
                result += 1

        # saving probability for p sims amount of times done
        p = result / sims
        # saving the probability to the list for later calculations
        estimates.append(p)
        # computing the confidence intervals for binomial distribution
        A = p - 1.96 * math.sqrt(p * (1 - p) / sims)
        Y = p + 1.96 * math.sqrt(p * (1 - p) / sims)
        # saving the values to the list for later calculations
        confintA.append(A)
        confintY.append(Y)

        # if the real probability is inside the confidence intervals, we add 1 to the win counter
        if A <= real_probability <= Y:
            confint_result += 1

    # prints the mean of the list ( Monty Hall probability )
    print(sum(estimates) / len(estimates))
    # prints the confidence intervals
    print(sum(confintA) / len(confintA))
    print(sum(confintY) / len(confintY))
    # prints the times our probability hits the confidence intervals
    # as our alpha was 0.05 we expect the value to be around 0.95
    print(confint_result / repeats)


if __name__ == '__main__':
    main()
