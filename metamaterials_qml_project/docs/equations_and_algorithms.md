# Equations and Algorithms

These expressions were reconstructed from the attached figures and encoded into prototype-ready mathematical forms.

## Metamaterials structure analysis
\[
\max_{n \in t} S_n(MM) \; \forall R_Q = R_P
\]
\[
\min_{m \in R_P} PF_m \; \forall R_Q, \quad PF_m = R_{Qt} - R_{Pt}
\]
\[
\min_{n \in t} \Delta frq_n \; \forall n \in R_Q
\]

## Case 1: Sequential tunable optimization-based structure analysis
\[
\rho_{To} = (1 - \rho_{LC})^{n-1}, \quad \forall n \in t
\]
\[
\rho_{LC} = \left(1 - \frac{R_Q eN}{R_Q e t}\right) + \sum_{m=1}^{n} E \times R_Q
\]
\[
PF_m(N) = \frac{1}{|R_P - R_Q + 1|} \cdot \rho(\phi_m)_n, \quad \forall n \in t
\]

### Algorithm 1
1. Initialize `(E, R_Q)`.
2. Compute `\sigma_To` using Equation (2).
3. If `PF_m(N)=1`, output `\rho_LC = Max`.
4. If `0 < PF_m(N) < 1`, output `\rho_LC = Min`.
5. If `PF_m(N)=0`, output `\rho_LC = 0`.
6. Finalize over `(E × R_Q)` and `(R_Q × t)`.

## Case 2: Non-tunable optimization-based structure analysis
\[
\rho_{NTo} = \rho_{To} \cdot PF_m(N) \left[(R_P - R_Q)\rho_{LC} - \left(\frac{R_P - R_Q}{N}\right)\frac{\phi_m}{R_{Q_t}}\right]A(D) + C(Sd)
\]
\[
A(D) = \int_0^t (\phi_m)^{t-1}(1-\phi_m)^{t-1} \, d(\phi_m)
\]

### Algorithm 2
1. Initialize `(E, t)`.
2. Compute `\sigma_NTo` using Equation (5).
3. If `A(D) > c(sd)`, output `\rho_{Tn}=0`.
4. If `A(D) < c(sd)`, output `\rho_{Tn}=1`.
5. If `A(D) = c(sd)`, output `\rho_{Tn}=(1-\rho_{LC})`.
6. Finalize the logical conditions of `A(D)` and `\rho_{Tn}`.

## Qubit learning process
\[
\phi_m(\alpha(C), Max_{ps}) = \left[R_P - \left(\frac{Q_i}{R_{Pe}}\right)\frac{1}{N} - PF_m(N) + 1\right]
\]
\[
\lambda = R_Q - \rho_{LC} \times N
\]
\[
\rho_{To}(t / \Delta frq_n) = \frac{1}{\sqrt{2N\lambda^2}} \exp\left[-\frac{R_Q - \rho_{LC} R_P}{\lambda}\right]
\]
\[
S_n(MM) = \max\left[\frac{\rho_{To} R_Q}{Q_i(N) - \rho_{LC} R_P}\right]
\]

## Convergence analysis
\[
R_P - \lambda = R_Q - \rho_{LC} \theta_c
\]
\[
(1 - \rho_{LC})^{n-1} = \frac{-R_P + \rho_{LC} - R_Q}{\sqrt{2\pi\lambda^2}}
\]
\[
R_P = \rho_{LC} R_Q - (1 - \rho_{LC})^{n-1}\sqrt{2\pi\lambda^2} \cdot \theta_c
\]
