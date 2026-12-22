"""f-I curve of a leaky integrate-and-fire neuron, derived and measured.

Phase 1 exercise. Derive the curve by hand first, then run this.
If your algebra and this script disagree to three figures, one of you is wrong
and finding out which is the point of the exercise.

Parameters are the fly simulator's: tau_m 20 ms, rest -52 mV,
threshold -45 mV, refractory 2.2 ms, reset to rest.
"""
from __future__ import annotations
import math

TAU_M = 20.0e-3      # s
V_REST = -52.0e-3    # V
V_TH = -45.0e-3      # V
T_REF = 2.2e-3       # s
R_M = 1.0            # ohm-equivalent; current is expressed as the voltage it drives


def rate_analytic(drive_v: float) -> float:
    """Firing rate in Hz for a constant input expressed as its steady-state
    voltage displacement above rest (drive_v = R_m * I).

    V(t) = V_rest + drive * (1 - exp(-t / tau))
    reaches V_th at t = -tau * ln(1 - (V_th - V_rest)/drive)
    so f = 1 / (t_ref + t).
    """
    gap = V_TH - V_REST
    if drive_v <= gap:
        return 0.0                      # never reaches threshold
    t_spike = -TAU_M * math.log(1.0 - gap / drive_v)
    return 1.0 / (T_REF + t_spike)


def rate_simulated(drive_v: float, dt: float = 1e-5, dur: float = 2.0) -> float:
    """Same neuron, integrated forward in time. Exact-exponential step so the
    result is not limited by dt."""
    v = V_REST
    decay = math.exp(-dt / TAU_M)
    v_inf = V_REST + drive_v
    refrac_steps = int(round(T_REF / dt))
    held = 0
    spikes = 0
    for _ in range(int(dur / dt)):
        if held > 0:
            held -= 1
            v = V_REST
            continue
        v = v_inf + (v - v_inf) * decay
        if v >= V_TH:
            spikes += 1
            v = V_REST
            held = refrac_steps
    return spikes / dur


def main() -> None:
    print(f"{'drive (mV)':>11} {'analytic Hz':>12} {'simulated Hz':>13} {'rel err':>9}")
    # 7.0 mV is exactly rheobase and lands on a floating-point knife edge:
    # the analytic form gives a tiny non-zero rate while the integration never
    # quite crosses threshold. That disagreement is real and worth understanding.
    for mv in (6, 7.5, 8, 10, 15, 20, 30, 50, 100):
        drive = mv * 1e-3
        a = rate_analytic(drive)
        s = rate_simulated(drive)
        err = abs(a - s) / a if a else 0.0
        print(f"{mv:>11} {a:>12.3f} {s:>13.3f} {err:>9.4f}")
    print()
    print("rheobase: drive must exceed", round((V_TH - V_REST) * 1e3, 2), "mV to fire at all")
    print("ceiling : 1 / t_ref =", round(1.0 / T_REF, 1), "Hz as drive goes to infinity")


if __name__ == "__main__":
    main()
