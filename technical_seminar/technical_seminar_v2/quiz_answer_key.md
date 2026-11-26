# Technical Quiz — Suggested Answers

Accept alternate answers when the student explains the engineering reasoning.

1. **Low sampling rate makes a fast signal appear slow.** This is aliasing. Choose a sampling rate that resolves the signal bandwidth and use suitable analog anti-alias filtering before conversion. Sampling below the needed rate loses information that a later digital filter cannot restore.
2. **Why ISR-safe APIs?** Interrupt context has different scheduling/blocking rules. An ISR should be short and bounded; use only APIs explicitly intended for ISR context, then defer longer work to a task.
3. **What remains safe if the GUI hangs?** The control/supervisory layer must preserve safe limits and fallback behavior. A GUI is not the authority for a time-critical protection decision.
4. **Noisy PID output chatters.** Inspect sensor wiring, raw data, calibration, sample timing, aliasing/noise, filtering delay, actuator resolution, and plant response before changing gains. Retuning can mask a measurement defect.
5. **Integral windup risk.** The integral term can continue accumulating while the actuator is saturated or control is unavailable. Recovery can produce excessive overshoot or slow recovery. Anti-windup and state handling can limit this.
6. **Why identify assembly target/settings?** Instructions, ABI, register conventions, and compiler optimizations depend on processor architecture, compiler, flags, and ABI. A generic C statement does not have one universal assembly sequence.
7. **Bounded AI use cases and conventional protection.** Examples: compressor anomaly detection, predictive maintenance, sensor fault classification, energy optimization. Independent conventional protections include temperature limits, compressor minimum ON/OFF timing, interlocks, actuator bounds, and safe fallback. AI output should be validated and constrained.

## In-class quick check

- Noisy reading and jittering control: inspect raw measurements and timing before retuning.
- Credible student project: requirements, readable code, repeatable build, tests, measured results, and stated limitations.
