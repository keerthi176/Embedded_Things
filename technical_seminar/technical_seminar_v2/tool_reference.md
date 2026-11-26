# Hardware and Software Tool Reference

The workshop plan names the following as examples. This list does not claim they were used in the presenter's project or that every item supports every processor. Confirm exact target, tool version, license, model/operator support, and board integration before making a compatibility claim.

## MCU development

- STM32CubeIDE and STM32CubeMX — STM32 configuration and development examples.
- Renesas e² studio and Renesas FSP — Renesas development examples.
- ESP-IDF — ESP32 development framework example.
- MCUXpresso — NXP development environment example.
- GCC and LLVM/Clang — compiler toolchains; target options and ABI matter.
- Keil MDK and IAR — commercial embedded development toolchains.

## Runtime and Linux

- FreeRTOS and Zephyr — RTOS examples; inspect ISR API, scheduling, and driver support for the target.
- U-Boot — bootloader example.
- Yocto and Buildroot — embedded Linux image/build systems.
- Qt — GUI framework example; confirm target and licensing fit.

## Refrigeration modeling and visualization

- Python — scripting, analysis, and integration environment.
- TESPy and CoolProp — thermodynamic modeling/property examples.
- NumPy/SciPy — numerical and scientific-computing examples.
- MATLAB/Simulink — modeling, simulation, and control-design examples.
- PyQt5 and Matplotlib — GUI and plotting examples.

## Embedded AI

- TensorFlow Lite for Microcontrollers / LiteRT for Microcontrollers — small-device inference workflow names; verify current package and target support.
- CMSIS-NN — optimized neural-network kernels for supported Arm Cortex-M use cases.
- STM32Cube.AI — STM32-oriented deployment workflow.
- Edge Impulse — data/model workflow with specific supported targets.
- PyTorch and ONNX — training/model interchange paths; a target still needs a compatible runtime/conversion route.

## Selection checklist

1. Exact processor, core, board, memory, and accelerator.
2. Compiler/runtime and supported instruction set/ABI.
3. Tool release, license, and long-term support expectations.
4. RAM, flash, power, latency, and boot-time limits.
5. Debug/programming and manufacturing test path.
6. Reproducible build, update path, and security maintenance.
