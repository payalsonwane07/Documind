# 08 Power Factor, Harmonics and Energy Saving

Scope: practical methods used by facility teams. Tariffs and penalty rules differ by state and utility; check your own bill.

## Q1. What is power factor and why does it matter?
**Answer:** Power factor = kW ÷ kVA. A low pf means more current for the same useful power, causing higher losses, voltage drop, bigger cables and transformers, and often penalty charges on the bill. Motors and transformers lower the pf (lagging); capacitors raise it.
**Target:** Many facilities aim for about 0.95 or above. Check your utility's rules for penalties and incentives.

## Q2. How do I calculate the capacitor kVAr needed? (worked examples)
**Formula:** kVAr = kW × (tan φ1 − tan φ2), where φ1 is the present and φ2 the target power factor angle.
**Example 1:** 200 kW, improve pf 0.80 to 0.95: tan φ1 = 0.75, tan φ2 = 0.329; kVAr = 200 × (0.75 − 0.329) = 84 kVAr, so install about 90 kVAr in steps.
**Example 2:** 150 kW, pf 0.85 to 0.95: tan φ1 = 0.620, tan φ2 = 0.329; kVAr = 150 × 0.291 = 43.7 kVAr, so about 45 kVAr.
**Note:** Use steps controlled by an APFC relay; do not overcompensate.

## Q3. How does an APFC panel work and what should I watch?
**Answer:** The APFC relay measures pf and switches capacitor steps in or out automatically to keep pf near the target.
**Watch:** Use detuned reactors where harmonics are present to avoid resonance. Check contactor and capacitor condition regularly. Do not overcompensate: a leading pf can raise voltage and upset a DG set. Switch capacitors off or interlock them when running on DG unless the DG supplier approves.

## Q4. What are harmonics and what problems do they cause?
**Answer:** Harmonics are currents or voltages at multiples of 50 Hz produced by non-linear loads such as VFDs, UPS, LED drivers, computers and rectifiers.
**Effects:** Overheating of neutrals and transformers, capacitor failures, nuisance tripping, noisy or unstable electronics, and meter errors.
**Measure and fix:** Measure THD with a power quality analyser. Solutions include detuned capacitor banks, passive or active harmonic filters, line reactors for VFDs, K-rated transformers, and larger neutrals. A voltage THD limit of about 5 percent at the point of common coupling is commonly referenced (IEEE 519).

## Q5. How much can I save by switching to LED lighting? (worked example)
**Example:** Replace 200 tube lights of 36 W (about 46 W with the magnetic choke) with 18 W LED tubes. Saving per fixture is about 28 W. Total saving = 200 × 28 W = 5.6 kW. At 10 hours a day for 26 days: 5.6 × 10 × 26 = 1,456 kWh per month. Multiply by your tariff to find the monthly saving and compare with the LED cost for the payback period.
**Extra benefit:** Lower heat load reduces air-conditioning energy too.

## Q6. How much energy does a VFD save on fans and pumps?
**Affinity laws:** Flow varies with speed; head or pressure with speed squared; power with speed cubed.
**Example:** A fan at 80 percent speed uses about 0.8³ = 51 percent of full power. At 70 percent speed: 0.7³ = 34 percent.
**Note:** Savings are large for centrifugal loads, but small for constant-torque loads. A VFD can add harmonics and may need filters and shielded cable.

## Q7. How do I manage maximum demand (MD) and peak charges?
**Answer:** Many tariffs charge for peak kVA (or kW) demand in a billing period. Reduce it by staggering motor and chiller starts, scheduling heavy loads outside peak periods, using an MD controller to shed non-critical loads, and improving pf (kVA falls when pf rises).
**Tip:** Review the demand profile from the meter data to find the peaks.

## Q8. How do I carry out a basic energy audit?
**Steps:** (1) Collect bills for 12 months and note the contract demand. (2) Measure with a power analyser at the incomer and major loads. (3) Create a baseline: kWh per month and per area. (4) Find losses: idle running equipment, oversized motors, poor pf, leaks, wrong HVAC setpoints, old lighting. (5) Rank savings by cost and payback. (6) Implement and verify with measurements.
**HVAC tip:** Setpoints around 24 to 26 °C are commonly recommended; each degree higher is commonly quoted to save a few percent of cooling energy.

## Q9. How do I read an electricity bill?
**Typical parts:** Fixed or demand charge (based on contract or recorded kVA), energy charge (kWh used), power factor penalty or incentive, fuel or power purchase adjustments, electricity duty and taxes, and meter rent. Time-of-day tariffs may apply.
**Tip:** Tariffs differ by state and category. Compare units and demand over months to spot abnormal consumption.
