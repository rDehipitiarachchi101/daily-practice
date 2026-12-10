# Linear programming

**Date:** 2026-12-10

**Linear programming (LP)** means finding the best value of a linear objective, like maximizing profit or minimizing cost, when the variables must satisfy linear inequality constraints. For example: maximize 3x + 2y subject to x + y ≤ 4, x + 3y ≤ 6 and x, y ≥ 0.

- **Geometry:** the constraints carve out a convex polygon (in higher dimensions, a polytope) called the *feasible region*. If an optimum exists, at least one is always at a corner (vertex) of it.
- **Algorithms:** the **simplex method** walks from vertex to better vertex. It's fast in practice but exponential in the worst case. **Interior-point** methods (and the ellipsoid method, in theory) run in polynomial time.
- **Possible outcomes:** a problem has an optimal solution, is *infeasible* (no point satisfies the constraints) or is *unbounded* (the objective can improve forever).
- **Duality:** every LP has a *dual* LP. For a maximization, any feasible dual solution gives an upper bound (weak duality), and at the optimum the two values are equal (strong duality). Max-flow = min-cut is a special case.
- **Uses:** many algorithms problems can be written as LPs, including max flow, shortest paths and scheduling. Requiring whole-number answers makes it *integer* programming, which is NP-hard.
