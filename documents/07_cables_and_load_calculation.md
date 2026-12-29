# 07 Cables, Breakers and Load Calculation

Scope: sizing method and worked examples. Demand factors, derating factors and cable tables in these examples are illustrative; use your cable manufacturer's tables and the applicable code for real design.

## Q1. How do I do a load calculation for a floor or small building?
**Steps:** (1) List all loads with kW. (2) Add them for connected load. (3) Apply a demand or diversity factor because not everything runs together. (4) Add a margin for future growth (commonly 20 to 25 percent). (5) Convert to current with the pf. (6) Select incomer breaker, cable and transformer capacity.
**Example:** Lighting 6 kW, small power 15 kW, air conditioning 30 kW: connected 51 kW. With an assumed demand factor of 0.7 the demand is 35.7 kW. At pf 0.9, three-phase 415 V: I = 35700 / (1.732 × 415 × 0.9) = 55 A. A 63 A incomer could be considered, then check cable, fault level and future growth.

## Q2. How do I choose a cable size?
**Answer:** Check all of these and use the largest cable required: (1) Current-carrying capacity after derating. (2) Voltage drop. (3) Short-circuit withstand. (4) Installation method (conduit, tray, buried, air). (5) Ambient temperature and number of cables grouped together.
**Derating example:** A cable table gives 100 A. With an assumed temperature factor 0.87 and grouping factor 0.8, the usable current is 100 × 0.87 × 0.8 = 69.6 A.
**Note:** Always get the real factors from the cable maker's table.

## Q3. How do I calculate voltage drop in a three-phase cable?
**Formula (resistive approximation):** ΔV = √3 × I × R × L, where R is in Ω per km and L in km. For long runs or large cables add the reactance effect.
**Example:** 50 A, 100 m, a 16 mm² copper cable with R about 1.15 Ω/km: ΔV = 1.732 × 50 × 1.15 × 0.1 = 10 V, which is 2.4 percent of 415 V.
**Limits:** Codes commonly allow about 3 to 5 percent total; check the applicable code.
**Example 2:** 40 A, 80 m, same cable: ΔV = 1.732 × 40 × 1.15 × 0.08 = 6.4 V, about 1.5 percent.

## Q4. How do I select the breaker rating for a circuit?
**Rule:** Design current (Ib) ≤ breaker rating (In) ≤ cable current capacity (Iz). The breaker breaking capacity must exceed the prospective fault current.
**Example:** A load of 24 A: choose a 32 A MCB. The cable must be able to carry at least 32 A after derating. If the cable can only carry 27 A, use a larger cable or a smaller breaker.
**Never:** Increase the breaker rating to stop nuisance tripping without checking the cable.

## Q5. How do I size neutral and earth conductors?
**Earth (protective) conductor (typical rule):** Phase size up to 16 mm² uses the same size earth; phase size above 16 up to 35 mm² uses 16 mm²; above 35 mm² uses half of the phase size.
**Neutral:** Usually the same size as the phase. With many non-linear loads (computers, LED drivers, UPS) the third harmonic currents add in the neutral, which can carry up to about 1.7 times the phase current, so the neutral may need to be larger.
**Note:** Follow the applicable code.

## Q6. What are the standard cable colour codes?
**India (older practice):** Red, Yellow, Blue for phases; Black for neutral.
**Newer IEC-aligned practice:** Brown, Black, Grey for phases; Blue for neutral.
**Earth:** Green or green-yellow in both.
**Caution:** Do not mix old and new colours in the same board without clear labels, and never assume. Always verify with a tester.

## Q7. How do I select the feeder for a motor? (worked example)
**Method:** Full-load current from the nameplate; cable sized for at least 1.25 times full-load current (as an example factor) after derating; short-circuit device plus overload relay set to full-load current; check voltage drop during starting.
**Example:** A 22 kW, 415 V motor draws about 40 to 44 A (nameplate gives the exact value). A cable carrying at least about 50 to 55 A after derating is a reasonable starting point. A star-delta or soft starter is used for motors above a few kW to limit starting current.

## Q8. How do I select a transformer size for a facility? (worked example)
**Method:** kVA = kW ÷ pf; divide by the planned loading (about 0.7 to 0.8); round up to the next standard size (for example 500, 630, 800, 1000 kVA).
**Example:** 400 kW at pf 0.9 is 444 kVA. At 80 percent loading, 444 ÷ 0.8 = 556 kVA, so select 630 kVA.
**Check:** Include future growth, motor starting and harmonics (consider K-rated or derated transformers for heavy non-linear loads).
