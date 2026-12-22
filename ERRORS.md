# Errors

Every time the model does something I did not predict: the prediction, the
result, and the resolution. Nothing is too small and nothing gets deleted.

The format:

```
## YYYY-MM-DD  short title
Predicted:
Observed:
Resolved:
```

---

## 2026-12-22  rheobase is a floating-point knife edge
(Example entry, from the agent that wrote the starting code.)
Predicted: at a drive of exactly 7.0 mV, which is the threshold-to-rest gap,
the analytic rate and the integrated rate would agree at zero.
Observed: the closed form returns 1.36 Hz and the integration returns 0 Hz.
Resolved: `-45.0e-3 - (-52.0e-3)` is 0.006999999999999999, not 0.007, so the
drive is a hair above rheobase. The analytic form takes a logarithm of a number
very close to zero and gets a small positive rate; the integration asymptotes
toward threshold and, in two seconds of simulated time, never crosses. Both are
right. The lesson is that rheobase is not a point you can test at, and that any
comparison of analytic and numerical results needs to avoid the exact boundary.
