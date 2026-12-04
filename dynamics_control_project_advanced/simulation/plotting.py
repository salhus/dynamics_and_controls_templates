import matplotlib.pyplot as plt
import numpy as np


def plot_history(history, title="Simulation Results", show=True, save_path=None,
                 state_names=None, reference_index=None):
    """Plot every state (and estimate, if any) plus the control input.

    reference_index -- state index whose reference should be overlaid.
    """
    t = np.asarray(history["t"])
    state = np.asarray(history["state"])
    u = np.asarray(history["u"])
    x_hat = np.asarray(history["x_hat"]) if "x_hat" in history else None
    n = state.shape[1]
    names = state_names or [f"State {i}" for i in range(n)]

    fig, axs = plt.subplots(n + 1, 1, figsize=(8, 2.2 * (n + 1)), sharex=True)
    fig.suptitle(title)

    for i in range(n):
        axs[i].plot(t, state[:, i], label="true")
        if x_hat is not None:
            axs[i].plot(t, x_hat[:, i], "--", label="estimate")
        if reference_index == i and "reference" in history:
            ref = np.asarray(history["reference"], dtype=float)
            if ref.ndim > 1:
                ref = ref[:, i]
            axs[i].plot(t, ref, ":", color="k", label="reference")
        axs[i].set_ylabel(names[i])
        axs[i].grid(True)
        if x_hat is not None or reference_index == i:
            axs[i].legend(loc="best", fontsize="small")

    axs[-1].plot(t, u)
    axs[-1].set_ylabel("Control u")
    axs[-1].set_xlabel("Time [s]")
    axs[-1].grid(True)

    fig.tight_layout()

    if save_path is not None:
        fig.savefig(save_path, dpi=120)

    if show:
        plt.show()
    else:
        plt.close(fig)

    return fig
