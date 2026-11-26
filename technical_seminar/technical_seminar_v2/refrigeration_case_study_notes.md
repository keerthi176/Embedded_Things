# Industrial Refrigeration Case Study Notes

The workshop plan describes a walk-in industrial refrigeration system and asks that it be the main applied example. This document is a factual scaffold: fill in each field from the actual project records. Do not leave an example value in place if it could be mistaken for a verified implementation detail.

## Verified project record — presenter to complete

- **Industrial problem and customer need:** [Presenter: describe the actual need and user.] 
- **Customer requirements:** [Presenter: add verified requirements and acceptance limits.]
- **Actual system architecture:** [Presenter: insert architecture diagram and identify each implemented/simulated block.]
- **Actual MCU/MPU and processor family:** [Presenter: add exact part and core, if used.]
- **Sensors and measurement ranges:** [Presenter: add exact sensor models, ranges, accuracy, and interface.]
- **Actuators and control hardware:** [Presenter: add compressor, fans, valve, drivers, protection hardware, and control method as verified.]
- **Communication interfaces:** [Presenter: add buses/network interfaces actually used.]
- **IDE, compiler, and firmware toolchain:** [Presenter: add exact names and versions.]
- **Software architecture:** [Presenter: describe bare-metal, RTOS, Linux, GUI, services, and boundaries as applicable.]
- **Control algorithm and PID implementation:** [Presenter: add gains only if verified; state sample time, limits, filtering, and anti-windup approach.]
- **Thermodynamic model:** [Presenter: identify assumptions, refrigerant properties, and modeling method.]
- **Tools actually used:** [Presenter: identify Python/TESPy/CoolProp/NumPy-SciPy/MATLAB-Simulink/PyQt5/Matplotlib only where true.]
- **Simulation vs physical implementation:** [Presenter: label each function as simulated, bench-tested, or deployed.]
- **Validation and testing:** [Presenter: add criteria, test setup, measured evidence, and known limitations.]
- **Debugging story:** [Presenter: describe the observed symptom, hypotheses, measurements, root cause, fix, and regression test.]
- **What was learned:** [Presenter: state lessons from actual work.]
- **Potential AI application:** [Presenter: describe a proposed use and clearly label it proposed, not deployed.]

## Conceptual refrigeration cycle

Evaporator absorbs heat from the cabinet. Compressor raises refrigerant pressure and temperature. Condenser rejects heat to the surroundings. Expansion valve reduces pressure before the refrigerant returns to the evaporator. Explain pressure, temperature, enthalpy, cooling capacity, heat rejection, and coefficient of performance (COP) only to the level supported by the project model and data.

## System layers to discuss

1. Industrial need and measurable customer/system requirements.
2. Refrigeration plant, heat transfer, cabinet load, and cycle model.
3. Sensors and actuators with verified ranges and interfaces.
4. Hardware and firmware/software architecture.
5. Control (PID or other verified method) and supervisory logic such as alarms, defrost, minimum compressor ON/OFF time, and fault handling.
6. GUI, networking, and data logging, if implemented.
7. Simulation, validation, debugging, and deployment boundary.

## Systematic setpoint debugging prompt

**Symptom:** the refrigerator does not reach the temperature setpoint.

1. Confirm the setpoint, operating mode, units, and time history.
2. Compare the installed sensor with an independent measurement; inspect placement, calibration, noise, stale data, wiring, and sample timing.
3. Review door openings, product load, ambient conditions, airflow, defrost, and insulation assumptions.
4. Check compressor, fan, valve, driver, protection state, and feedback where available.
5. Inspect control output, saturation, integral windup, minimum ON/OFF timing, alarms, and supervisory state.
6. Form one hypothesis, predict an observation, test safely, and log the result.
7. Add a regression test and update the requirements or model if needed.

## Demonstration

If a validated simulation exists, show current temperature, setpoint, PID response, compressor state, and temperature trend. Change load or setpoint. Ask students to predict the response, then compare it. Label simulation distinctly from physical measurement. A door-open event is a useful conceptual scenario, but do not claim it was tested unless it was.
