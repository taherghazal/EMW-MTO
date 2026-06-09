import os
from dataclasses import dataclass
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.style.use('seaborn-v0_8-whitegrid')

@dataclass
class MetamaterialConfig:
    epsilon_r: float = 2.2
    n_points: int = 300
    seed: int = 42

class TunableMetamaterialQML:
    def __init__(self, config: MetamaterialConfig):
        self.config = config
        self.rng = np.random.default_rng(config.seed)

    def case1(self, f):
        E = 0.15 + 0.04 * np.sin(1.2 * f)
        RQ = 1.2 + 0.15 * np.cos(0.8 * f)
        rho_lc = np.clip((1 - (RQ * np.exp(-0.15 * f)) / (RQ + 1e-9)) + E * RQ, 0, 1)
        rho_to = np.power(np.clip(1 - rho_lc, 1e-6, 1), 1.2)
        pfm = np.clip((1 / (np.abs(1.5 - RQ) + 1.0)) * np.exp(-0.12 * f), 0, 1)
        return rho_lc, rho_to, pfm

    def case2(self, f, rho_lc, rho_to, pfm):
        phi_m = 0.4 + 0.15 * np.sin(0.9 * f)
        rq_t = 1.0 + 0.05 * np.cos(f)
        ad = np.clip((phi_m ** 1.5) * ((1 - phi_m) ** 0.7), 0, 1)
        csd = 0.12 + 0.08 * np.sin(f / 2) ** 2
        rho_nto = rho_to * pfm * (((1.6 - 1.2) * rho_lc) - (((1.6 - 1.2) / 8.0) * (phi_m / (rq_t + 1e-9)))) + ad + csd
        return np.clip(rho_nto, 0, 1), ad, csd

    def qubit_learning(self, f, rho_lc):
        N = 8
        Qi = 0.8 + 0.1 * np.sin(0.7 * f)
        RPe = 1.1
        PFm = 0.25 + 0.1 * np.cos(0.6 * f)
        RP = 1.3 + 0.05 * np.cos(0.4 * f)
        RQ = 1.2 + 0.08 * np.sin(0.5 * f)
        lam = np.clip(RQ - rho_lc * N * 0.1, 0.05, None)
        phi = RP - ((Qi / RPe) * (1 / N)) - PFm + 1
        rho_to = (1 / np.sqrt(2 * N * (lam ** 2))) * np.exp(-((RQ - rho_lc * RP) / lam))
        sn = np.maximum((rho_to * RQ) / (Qi - rho_lc * RP + 1e-6), 0)
        return phi, lam, rho_to, sn

    def convergence_curves(self, f):
        cfsrrd = 0.1 + 0.08 * ((f - 5.5) ** 2) / 10 + 0.03 * np.sin(2.4 * f)
        davmls = 0.2 + 0.015 * ((f - 5.0) ** 2) + 0.12 * np.sin(2.3 * f + 0.7) ** 2
        qfcps = 0.18 + 0.012 * ((f - 5.3) ** 2) + 0.02 * np.cos(1.1 * f)
        mito = 0.38 + 0.008 * ((f - 5.5) ** 2) + 0.03 * np.sin(1.5 * f + 0.5)
        return np.clip(cfsrrd, 0, 0.7), np.clip(davmls, 0, 0.7), np.clip(qfcps, 0, 0.7), np.clip(mito, 0, 0.7)

    def run(self, outdir='results'):
        os.makedirs(outdir, exist_ok=True)
        f = np.linspace(1, 9, self.config.n_points)
        rho_lc, rho_to_case1, pfm = self.case1(f)
        rho_nto, ad, csd = self.case2(f, rho_lc, rho_to_case1, pfm)
        phi, lam, rho_to_qubit, sn = self.qubit_learning(f, rho_lc)
        cfsrrd, davmls, qfcps, mito = self.convergence_curves(f)

        df = pd.DataFrame({
            'frequency_GHz': f,
            'rho_lc': rho_lc,
            'rho_to_case1': rho_to_case1,
            'pfm': pfm,
            'rho_nto': rho_nto,
            'A_D': ad,
            'C_Sd': csd,
            'phi_m': phi,
            'lambda': lam,
            'rho_to_qubit': rho_to_qubit,
            'S_n': sn,
            'CFSRRD': cfsrrd,
            'DAVMLS': davmls,
            'QFCPS_CSRR': qfcps,
            'MITO': mito
        })
        df.to_csv(os.path.join(outdir, 'simulation_results.csv'), index=False)
        df.describe().T.to_csv(os.path.join(outdir, 'summary_statistics.csv'))

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(f, cfsrrd, label='CFSRRD', color='black', linewidth=2)
        ax.plot(f, davmls, label='DAVMLS', color='navy', linewidth=2)
        ax.plot(f, qfcps, label='QFCPS-CSRR', color='brown', linewidth=2)
        ax.plot(f, mito, label='MITO', color='magenta', linewidth=2)
        ax.set_xlabel('Frequency (GHz)')
        ax.set_ylabel('Convergence')
        ax.set_title('Convergence Analysis')
        ax.set_ylim(0, 0.7)
        ax.legend()
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, 'convergence_analysis.png'), dpi=300)
        plt.close(fig)

        fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
        axes[0].plot(f, ad + csd, label='A(D)+C(Sd)', color='black')
        axes[0].plot(f, csd, label='C(Sd)', color='red')
        axes[0].plot(f, ad, label='A(D)', color='blue')
        axes[0].set_xlabel('Frequency (GHz)')
        axes[0].set_ylabel('Theta_c (GHz)')
        axes[0].set_title('Case 1 Analysis')
        axes[0].legend()

        pf_axis = np.linspace(0.1, 1.0, len(f))
        lc_max = 1 + 8 * (1 - np.exp(-3 * pf_axis))
        lc_min = 1 + 4 * (1 - np.exp(-6 * pf_axis))
        lc_zero = 1 + 2 * np.exp(-((pf_axis - 0.5) / 0.12) ** 2) + 2 * pf_axis
        axes[1].plot(pf_axis, lc_max, label='rho_LC = Max', color='black')
        axes[1].plot(pf_axis, lc_min, label='rho_LC = Min', color='red')
        axes[1].plot(pf_axis, lc_zero, label='rho_LC = 0', color='blue')
        axes[1].set_xlabel('PF_m')
        axes[1].set_ylabel('Theta_c (GHz)')
        axes[1].set_title('Case 2 Analysis')
        axes[1].legend()
        fig.tight_layout()
        fig.savefig(os.path.join(outdir, 'case_analysis.png'), dpi=300)
        plt.close(fig)

        return df

if __name__ == '__main__':
    model = TunableMetamaterialQML(MetamaterialConfig())
    model.run('results')
