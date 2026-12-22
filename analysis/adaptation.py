"""Spike-frequency adaptation for a leaky integrate-and-fire neuron.

A reference implementation to port into the fly simulator's engine.py.
The model has no adaptation, which is why strong sustained input such as the
geosmin case runs away instead of settling. One extra state variable fixes it.

Mechanism: each spike adds DELTA_G to an adaptation conductance g_a, which
decays with time constant TAU_A and pulls the membrane toward E_A. The cell
therefore fires fast at onset and settles to a lower steady rate, which is
what real neurons do and what the current model cannot do.
"""
from __future__ import annotations
import math

TAU_M = 20.0e-3
V_REST = -52.0e-3
V_TH = -45.0e-3
T_REF = 2.2e-3

TAU_A = 150.0e-3     # adaptation decay; 50-200 ms is the usual range
DELTA_G = 0.05       # conductance added per spike, in units of 1/R_m
E_A = -70.0e-3       # reversal of the adaptation current, below rest


def run(drive_v: float, dur: float = 1.0, dt: float = 1e-4, adapt: bool = True):
    """Return spike times for a constant drive, with or without adaptation."""
    v, g_a, held = V_REST, 0.0, 0
    refrac_steps = int(round(T_REF / dt))
    spikes = []
    steps = int(dur / dt)
    for i in range(steps):
        t = i * dt
        g_a *= math.exp(-dt / TAU_A)
        if held > 0:
            held -= 1
            v = V_REST
            continue
        # dV/dt = (V_rest - V)/tau + drive/tau + g_a * (E_a - V)/tau
        dv = (V_REST - v + drive_v) / TAU_M
        if adapt:
            dv += g_a * (E_A - v) / TAU_M
        v += dv * dt
        if v >= V_TH:
            spikes.append(t)
            v = V_REST
            held = refrac_steps
            if adapt:
                g_a += DELTA_G
    return spikes


def window_rate(spikes, lo, hi):
    return sum(1 for s in spikes if lo <= s < hi) / (hi - lo)


def rates(spikes, dur, bins=10):
    """Firing rate per time bin, to show onset against steady state."""
    width = dur / bins
    return [window_rate(spikes, b * width, (b + 1) * width) for b in range(bins)]


def main() -> None:
    dur = 1.0
    print("onset is the first 50 ms, steady is the last 300 ms\n")
    for drive_mv in (12, 30, 60):
        drive = drive_mv * 1e-3
        for label, adapt in (("no adaptation", False), ("adaptation   ", True)):
            sp = run(drive, dur, adapt=adapt)
            onset = window_rate(sp, 0.0, 0.05)
            steady = window_rate(sp, 0.7, 1.0)
            drop = 1 - steady / onset if onset else 0
            print(f"  drive {drive_mv:>3} mV  {label}  onset {onset:6.0f} Hz   "
                  f"steady {steady:6.0f} Hz   drop {drop:5.0%}")
        print()
    print("Port: add g_a per neuron, decay it each step, add the g_a*(E_a - V) term,")
    print("and increment g_a on every spike. Then re-run the geosmin case at 35 and 50 Hz.")


if __name__ == "__main__":
    main()
