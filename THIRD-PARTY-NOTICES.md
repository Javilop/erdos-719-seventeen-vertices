# Sources and scope

The article cites Erdős's formulation of the problem of Erdős and Sauer and the link reduction by C. Davis and contributors. The two earlier results used in Theorem 1 are listed with fixed revisions in the [README](README.md).

The cyclic lower bound and binary Steiner quadruple system are classical. The incidence bookkeeping and parts of the checking code adapt Javi Lopez's [sixteen-point calculations](https://github.com/Javilop/erdos-719-sixteen-vertices/tree/f33d5afc34c67b515308e599f58d2d7edab4a24c). That work uses the same MIT license for the original code and CC BY 4.0 for the text and data.

HiGHS through SciPy was used to find multipliers for the inequalities. The proof checker needs only integer arithmetic and the Python standard library. The repository distributes no solver.
