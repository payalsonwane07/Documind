# 06 UPS, DG Sets and Changeover

Scope: choosing and operating UPS and DG systems in facilities. Verify with the manufacturer's data.

## Q1. What are the types of UPS and which should I use?
**Answer:** Offline (standby) UPS: cheapest; switches to battery on failure with a short transfer time. Line-interactive: adds voltage regulation; common for small offices. Online double-conversion UPS: the load is always supplied through the inverter, so there is no transfer break and the output is clean; used for servers, data rooms and critical equipment.
**Rule:** Use online UPS for critical IT and control loads; line-interactive for general desktops.

## Q2. How do I size a UPS with a worked example?
**Method:** Total load in kW ÷ UPS power factor (kW per kVA) gives the kVA needed. Keep the UPS loaded at about 80 percent or less for headroom and efficiency, and add growth.
**Example:** A 40 kW load. A 50 kVA UPS with a 0.9 output power factor gives only 45 kW, so loading is 89 percent, which is too high. A 60 kVA UPS gives 54 kW, loading 40 / 54 = 74 percent, which is good.
**Check:** Use kW, not just kVA, because modern UPS units are rated at pf 0.9 to 1.0.

## Q3. How do I estimate UPS battery backup time?
**Method:** Usable energy ≈ battery voltage × Ah × usable fraction (about 0.8) × inverter efficiency (about 0.9). Backup time = usable energy ÷ load power.
**Example (rough):** 20 batteries of 12 V, 100 Ah on a 240 V bus: 240 × 100 = 24 kWh; × 0.8 × 0.9 = about 17 kWh. At 5 kW the theoretical time is about 3.5 hours.
**Important:** Real runtime is shorter because high discharge rates reduce capacity and batteries age. Always use the manufacturer's discharge tables and test with a real load.

## Q4. How do I size a DG set with a worked example?
**Method:** kVA = kW ÷ power factor. Load the DG at about 70 to 80 percent, and check starting of the largest motor.
**Example:** A 120 kW load at pf 0.8 needs 150 kVA. At 80 percent loading, 150 ÷ 0.8 = 188 kVA, so select a 200 kVA DG.
**Motor starting:** DOL starting current can be five to seven times full-load current and causes a large voltage dip. Use star-delta, soft starters or VFDs to reduce it.

## Q5. How does an Automatic Transfer Switch (ATS) / changeover work?
**Sequence:** Mains fails; the controller waits a short delay to confirm; it starts the DG; once the DG voltage and frequency are stable, the load transfers to the DG. When mains returns and stays stable for a set time, the load transfers back, and the DG cools down and stops.
**Safety:** Mechanical and electrical interlocks must prevent mains and DG from being connected together, otherwise power can backfeed into the utility network and endanger line staff and equipment.
**Note:** Whether to switch the neutral (four-pole ATS) depends on the earthing design; follow the design drawings.

## Q6. What protections does a DG set have?
**Typical protections:** Low oil pressure, high coolant temperature, overspeed, overcrank (failed start), under/over voltage and frequency, and overload or short circuit on the alternator.
**Care:** Do not bypass trips to keep a DG running. Altitude and high temperature reduce DG output (derating).

## Q7. What is wet stacking and how do I avoid it?
**Answer:** Running a diesel engine for long at very low load causes incomplete combustion, so unburnt fuel and carbon build up in the exhaust and engine. This reduces performance and life.
**Avoid:** Run on at least about 30 to 50 percent of rated load during tests, size the DG correctly, and use a load bank periodically.

## Q8. What should I consider when running a UPS from a DG set?
**Issues:** A UPS rectifier draws distorted current, and battery charging adds load after a long outage. This can cause DG voltage distortion and unstable running.
**Guidance:** Size the DG generously for the UPS (commonly one and a half to two times the UPS kVA is suggested), consider input filters or a UPS with a low-harmonic rectifier, and use a UPS "generator mode" setting where available. Confirm sizing with the UPS and DG suppliers.
