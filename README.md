# Time Pressure and Decision Quality – Simulation Study

This  implements the Monte Carlo simulation described in Section 5
of the project proposal.

# Model Overview
- Each participant completes 20 binary decision tasks
- Decision quality follows a Bernoulli process
- Individual accuracy varies across participants and is modeled using a Beta distribution
- Time pressure shifts the distribution of accuracy, not just the mean

# Key Assumptions
E[p | LowTP] ≈ 0.75  
E[p | HighTP] ≈ 0.60  

# Output
The simulation estimates statistical power for detecting a difference in mean
decision quality using a two-sample t-test.
