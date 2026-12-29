# 01 Electrical Basics and Formulas (for facility teams)

Scope: core formulas with worked examples. Values assume India: 230 V single-phase, 415 V three-phase, 50 Hz. Verify with your site standards and local code. This is training material, not a substitute for a qualified electrical engineer.

## Q1. How do I use Ohm's law and the power formulas?
**Answer:** V = I × R. Power P = V × I = I² × R = V² / R. Use them to find current, resistance or power when two of the three are known.
**Example:** A 230 V, 2 kW heater draws I = P / V = 2000 / 230 = 8.7 A. Its resistance is R = V² / P = 230² / 2000 = 26.5 Ω.
**Common mistake:** Ignoring supply voltage changes. If voltage falls 10 percent, a purely resistive heater's power falls about 19 percent, because power varies with the square of voltage.

## Q2. How do I calculate load current for single-phase and three-phase loads?
**Answer:** Single-phase: I = P / (V × pf). Three-phase: I = P / (√3 × V_line × pf), where P is in watts and V_line is the line-to-line voltage (415 V). For motors, use input power = shaft output / efficiency.
**Example 1:** A 3 kW single-phase geyser at 230 V, pf 1: I = 3000 / 230 = 13 A.
**Example 2:** A 30 kW three-phase load at 415 V, pf 0.85: I = 30000 / (1.732 × 415 × 0.85) = 30000 / 611 = 49 A.
**Example 3:** A 15 kW motor at 415 V, pf 0.85, efficiency 0.9: input = 15 / 0.9 = 16.7 kW, so I = 16667 / 611 = 27 A.
**Tip:** Rule of thumb for 415 V three-phase motors: about 1.8 to 2 A per kW. Always confirm with the nameplate.

## Q3. What is the difference between kW, kVA and kVAr, and how are they related?
**Answer:** kW is real power doing useful work. kVA is apparent power (voltage × current). kVAr is reactive power that magnetises motors and transformers. Relations: kVA² = kW² + kVAr², and power factor = kW / kVA.
**Example:** A 100 kVA transformer or DG at pf 0.8 can supply 100 × 0.8 = 80 kW. The reactive part is √(100² − 80²) = 60 kVAr.
**Common mistake:** Sizing a transformer or DG using kW only. Equipment is rated in kVA, so a low pf means fewer usable kW.

## Q4. How are line and phase values related in star and delta connections?
**Answer:** Star: V_line = √3 × V_phase and I_line = I_phase. Delta: V_line = V_phase and I_line = √3 × I_phase.
**Example:** On a 415 V system the star phase voltage is 415 / 1.732 = about 240 V (nominally 230 V). A delta-connected motor winding carrying 10 A per phase draws a line current of 17.3 A.
**Note:** A star-delta starter connects the motor in star at start, so each winding sees about 58 percent of line voltage and starting current is about one-third of direct-on-line.

## Q5. How do I calculate energy (kWh) and monthly consumption?
**Answer:** Energy (kWh) = power (kW) × hours. One "unit" on the bill is 1 kWh.
**Example:** 10 fans of 75 W running 10 hours a day for 30 days: 0.75 kW × 10 h = 7.5 kWh per day, 225 kWh per month. At an example tariff of ₹8 per unit this is ₹1,800 (actual tariffs differ by state and consumer category).
**Tip:** For loads that cycle on and off, use measured average power from a power analyser, not the nameplate.

## Q6. How do I find the resistance and voltage drop of a conductor?
**Answer:** R = ρ × L / A. For copper ρ is about 0.0175 Ω·mm²/m at 20 °C; for aluminium about 0.028 Ω·mm²/m. Resistance rises with temperature. For a single-phase circuit, use the go and return length.
**Example:** 100 m of 4 mm² copper: one-way R = 0.0175 × 100 / 4 = 0.44 Ω; loop resistance 0.88 Ω. At 20 A the drop is about 17.5 V, which is 7.6 percent of 230 V, too high. A larger cable is needed.

## Q7. How do series and parallel circuits behave?
**Answer:** Series: same current through all parts; voltages add; R_total = R1 + R2. Parallel: same voltage across all branches; currents add; 1/R_total = 1/R1 + 1/R2.
**Example:** 20 Ω and 30 Ω in parallel give (20 × 30) / (20 + 30) = 12 Ω. Building wiring is parallel, so adding loads increases the total current and the load on the breaker.

## Q8. How do I find motor speed from poles and frequency?
**Answer:** Synchronous speed N_s = 120 × f / P (RPM). Induction motors run slightly below this by the slip.
**Values at 50 Hz:** 2-pole 3000, 4-pole 1500, 6-pole 1000, 8-pole 750 RPM. A 4-pole motor typically runs near 1440 to 1480 RPM at full load.
**Example:** Slip = (N_s − N) / N_s. For N = 1440 RPM, slip = (1500 − 1440) / 1500 = 4 percent.

## Q9. How do I convert between HP, kW and TR?
**Answer:** 1 HP = 0.746 kW; 1 kW = 1.34 HP. 1 TR (ton of refrigeration) = 3.517 kW of cooling effect, which is not the same as electrical input.
**Example:** A 50 HP motor is about 37.3 kW (shaft output). Electrical input is higher because of efficiency.
**Note:** Electrical input per TR varies with the equipment. Older split ACs use roughly 1 to 1.3 kW per TR; efficient chillers use much less.
