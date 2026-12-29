#### Light from a star
 
A star sends light out in every direction. The total light power it gives out is its luminosity, *L*. By the time that light reaches us it has spread over a huge sphere whose radius is our distance from the star, *d*. A sphere’s surface area is 4π*d*<sup>2</sup>, so the light arriving on each square meter of a telescope is:
 
$$
F = \frac{L}{4\pi d^{2}}
$$
 
*F* is the **flux**, the light power arriving per square meter. Double the distance and the flux drops to a quarter, because the same light is spread over four times the area. A star’s distance does not change during the observations, so its flux would stay steady if nothing got in the way. A telescope measures *F* again and again at equal steps, and that list of measurements is a **light curve**. In this project each star’s light curve is one row of 3,197 numbers: the column number is time, and the value is the flux.
 
#### What a transit looks like
 
When a planet passes between its star and us, it covers a small part of the star’s bright disk. The flux drops a little, stays low while the planet crosses, and comes back up when it leaves (Figure 1). The dip has three measurements:
 
- **depth**: how far the brightness drops. A bigger planet makes a deeper dip.
- **duration**: how long the dip lasts, usually a few hours, so a few steps in this file.
- **period**: the time from one dip to the next, which is the planet’s orbit. A real planet comes back on schedule, so its dips are evenly spaced.
 
![Figure 1](figures/phys_transit_frames.png)
 
*Figure 1. One transit, frame by frame. The numbers on the light curve match the five pictures: 1 before the planet arrives, 2 as it enters, 3 in the middle, 4 as it leaves, 5 after. The planet here is 0.15 times the star’s radius, larger than any real planet would look, so you can see it. The bottom of the dip is curved, not flat, because a star looks darker near its edge than in its middle (limb darkening), so the planet blocks less light near the edge.*
 
#### How deep is the dip? The planet’s size
 
From far away, the star looks like a flat bright disk of radius *R*<sub>★</sub> and the planet like a small dark disk of radius *R*<sub>p</sub>. The share of light blocked is the share of the star’s disk that the planet covers:
 
$$
\delta = \frac{\Delta F}{F} = \frac{\pi R_{p}^{2}}{\pi R_{\star}^{2}} = \left(\frac{R_{p}}{R_{\star}}\right)^{2}
$$
 
δ (the Greek letter delta) is the **depth**, written as a fraction of the star’s light, and Δ*F* is how much the flux drops. The two π’s cancel, so the depth is simply the square of the radius ratio. For the Earth crossing the Sun:
 
$$
\delta_{\mathrm{Earth}} = \left(\frac{6\,371\ \mathrm{km}}{695\,700\ \mathrm{km}}\right)^{2} \approx 0.000\,084 = 84\ \text{parts per million}
$$
 
So the Earth dims the Sun by 84 parts in a million, less than a hundredth of one percent. Jupiter is about 11 times wider than the Earth, so it blocks about 120 times more light (Figure 2).
 
| Planet crossing the Sun | Radius | *R*<sub>p</sub> ÷ *R*<sub>★</sub> | Depth δ |
| --- | --- | --- | --- |
| Earth | 6,371 km | 0.0092 | 84 parts per million (0.0084%) |
| Neptune | 24,622 km | 0.0354 | 1,253 parts per million (0.13%) |
| Jupiter | 69,911 km | 0.1005 | 10,098 parts per million (1.0%) |
 
![Figure 2](figures/phys_area_to_scale.png)
 
*Figure 2. (Left) The Sun with Jupiter and the Earth drawn to scale. (Right) The dip each would make. Each step along the bottom axis is ten times the one before, so that the Earth’s tiny dip and Jupiter’s large one fit on the same chart.*
 
Turned around, the same equation gives a planet’s size from a measured depth:
 
$$
R_{p} = R_{\star}\,\sqrt{\delta}
$$
 
Your version 1 cannot use this yet. The Kaggle file has had each star’s normal brightness removed (Chapter 1), so you can measure how far the flux drops, Δ*F*, but not what it dropped from, *F*. Version 2, with real TESS data, can.
 
#### Why most planets never transit for us
 
A transit happens only if the planet’s orbit is lined up almost edge-on from where we stand. Tilt the orbit a little and the planet passes above or below the star, and there is no dip at all (Figure 3). For an orbit tilted at random, the chance that it lines up is about:
 
$$
p \approx \frac{R_{\star}}{a}
$$
 
where *R*<sub>★</sub> is the star’s radius and *a* is the radius of the planet’s orbit. The Earth’s orbit is 215 times the Sun’s radius, so *p* ≈ 1 ÷ 215, about 0.47%: only about 1 in 215 distant observers, placed at random, would ever see the Earth transit. A “hot Jupiter” that orbits at one twentieth of the Earth’s distance lines up for 9.3% of them. That is one reason transit searches find so many planets close to their stars: those are the easy ones to catch.
 
![Figure 3](figures/phys_orbit_alignment_3d.png)
 
*Figure 3. The same orbit seen in 3D, edge-on (left) and tilted by 30 degrees (right). The dashed line and arrow point to the telescope, far away. The bottom row is what the telescope sees: on the left the planet’s path runs straight across the star’s face, so there is a transit; on the right the path passes above the star, so the star never dims.*
 
#### How long a transit lasts, and how often it comes back
 
A planet closer to its star goes around faster and in less time. Johannes Kepler found the rule in 1619 (his third law), and Isaac Newton later explained it with gravity:
 
$$
P^{2} = \frac{4\pi^{2}}{G M_{\star}}\, a^{3}\qquad\text{for a star like the Sun:}\qquad\left(\frac{P}{1\ \text{year}}\right)^{2} = \left(\frac{a}{1\ \text{AU}}\right)^{3}
$$
 
*P* is the orbital period, *a* the orbit’s radius, *M*<sub>★</sub> the star’s mass and *G* the gravitational constant. For a star like the Sun the second form is easy to use: 1 AU (an astronomical unit, the Earth’s distance from the Sun, about 150 million km) gives 1 year. A hot Jupiter at 0.05 AU takes √(0.05<sup>3</sup>) = 0.0112 years, which is 4.08 days. (As a check, putting *G*, the Sun’s mass and 1 AU into the first form gives 365.2 days.)
 
A transit lasts as long as the planet takes to cross the star’s disk. For a planet crossing through the middle:
 
$$
T_{\mathrm{dur}} \approx \frac{P}{\pi}\cdot\frac{R_{\star}}{a}
$$
 
For the Earth this is (365.25 ÷ π) × (1 ÷ 215) ≈ 0.54 days, about 13 hours. For the hot Jupiter it is about 2.9 hours, because it races along at about 133 km/s, more than four times the Earth’s 29.8 km/s. If each step in the file is 30 minutes, 2.9 hours is about 6 steps, which is why the injection test in Chapter 5 uses 6-step transits.
 
Now the most important limit in the whole project. Each star’s record is 3,197 steps long. If each step is 30 minutes:
 
$$
3\,197 \times 30\ \text{min} \approx 66.6\ \text{days},\qquad 3 \text{ dips need } 2P \le 66.6 \text{ days, so } P \le 33.3\ \text{days}
$$
 
Your check_period function needs at least 3 dips. So a planet whose period is longer than about 33 days can never be called periodic in this data, and one longer than 22.2 days (a third of the record) is caught only if its first dip comes early enough (Figure 4). The Earth, at 365 days, would show one dip at most. Your search hunts planets close to their stars, and your README should say so.
 
![Figure 4](figures/phys_periods_window.png)
 
*Figure 4. Which periods give 3 dips in a 66.6-day record (if each step is 30 minutes; the file does not say). Each triangle is one dip. With a 30-day period, a planet whose first dip falls on day 4 shows 3 dips, but one whose first dip falls on day 16 shows only 2.*
 
#### What else makes dips and spikes
 
Stars do other things that can look like transits, or hide them (Figure 5). Your program has an answer for each:
 
| Look-alike | What it looks like | How your program handles it |
| --- | --- | --- |
| Starspots | Slow rises and falls over days | flatten removes anything slower than its window |
| Flares | Sudden short spikes *upward* | flatten clips high points; dips are only ever looked for below |
| Random noise | Single low points scattered at random | a dip must be at least 2 points long, and must repeat |
| Eclipsing binary | Two stars eclipsing each other: deep dips, often alternating deep and shallow | measure flags dips whose odd and even depths differ |
 
![Figure 5](figures/phys_lookalikes.png)
 
*Figure 5. The four shapes your program meets, as made-up examples. (a) A planet: equal dips, evenly spaced, with flat bottoms. (b) Two stars eclipsing each other: deep, V-shaped dips that take turns with shallow ones. (c) Starspots: dark patches carried around as the star spins make a slow wave. (d) A flare: a sudden brightening that fades away.*
 
#### Noise, the mean, the median and the MAD
 
Every measurement wobbles a little. Light arrives as separate packets (photons), a few more in one step and a few fewer in the next, and neither the camera nor the star is ever perfectly still. That wobble is **noise**, and you need one number for its size. The usual average is the mean: add up all *N* values and divide by *N*.
 
$$
\bar{x} = \frac{1}{N}\sum_{i=1}^{N} x_{i}
$$
 
The mean has a weakness: one bad value drags it a long way (Figure 6). The median, the middle value once the list is sorted, does not care how far away a bad value is. The same idea gives a spread that bad values cannot drag, the median absolute deviation (MAD):
 
$$
\mathrm{MAD} = \operatorname{median}\bigl(\,|x_{i} - \operatorname{median}(x)|\,\bigr),\qquad \sigma \approx 1.4826 \times \mathrm{MAD}
$$
 
For ordinary random noise, 1.4826 × MAD equals the standard deviation σ (the Greek letter sigma), the usual measure of spread. That number is what your noise_level function returns.
 
A worked example:
 
| Step | Values: 10, 11, 9, 10, 50 |
| --- | --- |
| Mean | 90 ÷ 5 = 18. One bad point dragged it far from the typical value. |
| Median | Sort: 9, 10, 10, 11, 50. The middle value is 10. The bad point changed nothing. |
| Distances from the median | 0, 1, 1, 0, 40 |
| MAD | Sort the distances: 0, 0, 1, 1, 40. The middle value is 1. |
| Noise | 1.4826 × MAD = 1.48. (For ordinary random noise, 1.4826 × MAD equals the standard deviation.) |
 
![Figure 6](figures/phys_mean_vs_median.png)
 
*Figure 6. The five values from the worked example. The mean (18) lands where no value is; the median (10) stays with the typical values.*
 
#### Why “3 × noise”, two points and a repeat
 
Random noise has a bell shape: most points sit near the middle, and the further from it, the rarer they are (Figure 7b). In your program a point counts as low when
 
$$
x_{i} < -k\,\sigma
$$
 
with *k* = 3 unless you change it. If the noise were perfectly random, about 1 point in 741 would fall below −3σ just by chance. With 3,197 points per star, that is about 4 lucky low points in every star, planet or not (the made-up star in Figure 7 happens to have 3). So one low point means nothing. Two low points in a row happen by chance in only about 1 star in 172, and three such dips evenly spaced is far rarer still. That is why the program asks for at least two points per dip and at least three evenly spaced dips before it calls a star periodic. Real stars are messier than perfect random noise, which is exactly why you test on them.
 
![Figure 7](figures/phys_noise_strip.png)
 
*Figure 7. (a) A made-up star with pure noise and no planet: a few points still fall below the dashed −3 × noise line (large black dots). (b) The same 3,197 points counted by height: the bell shape. Its tail below the line is so thin you can barely see it, which is the point.*
 
#### Averaging, folding and signal-to-noise
 
Averaging beats noise. Average *N* noisy points and the noise of the average shrinks:
 
$$
\sigma_{\mathrm{avg}} = \frac{\sigma}{\sqrt{N}}
$$
 
Average 4 points and the noise halves; average 16 and it drops to a quarter (Figure 8b). That is why a long dip is easier to trust than a short one, and why measure combines depth and length into one signal-to-noise number:
 
$$
\mathrm{SNR} = \frac{d}{\sigma}\,\sqrt{N_{\mathrm{in}}}
$$
 
*d* is the average depth of the dips in the file’s units, σ the noise, and *N*<sub>in</sub> the number of points inside all the dips together. For 4 dips of 3 points each, depth 6 and noise 2:
 
$$
\mathrm{SNR} = \frac{6}{2}\,\sqrt{12} \approx 10.39
$$
 
Professional searches go one step further. They stack every transit on top of the others at the right period, which is called **folding**, and then average. In Figure 8, twelve transits only 1.5 × noise deep are hidden in a made-up star: invisible point by point (a), but plain once folded at the right period and averaged (c). Your program does not fold, because trying thousands of periods on thousands of stars is too slow in plain Python. It is a good idea for version 2, and a good answer to the last practice question in the Conclusion.
 
![Figure 8](figures/phys_averaging_folding.png)
 
*Figure 8. (a) Twelve shallow transits (triangles) hidden in noise. (b) How the noise of an average falls as more points are averaged: 1 ÷ √N. (c) The same curve folded at its true period of 280 steps; the open circles are averages of 8-step slices. The 96 points inside the transits average out to a clear dip.*
 
#### Putting it together
 
Figure 9 runs the whole search on one made-up star: a transit, the raw light curve, the curve after flattening with the threshold drawn in, and the dips found with the gaps between them. Chapter 2 turns each step into a function.
 
![Figure 9](figures/transit_pipeline_illustration.png)
 
*Figure 9. How the search works, shown on a made-up light curve (not real K2 data). (a) A transit. (b) The raw curve: a slow wave from starspots is bigger than the dips, and there is one flare. (c) After subtracting a running median over 49 steps, the dips stand out below the dashed threshold at 3 × noise. (d) The dips found and the gaps between them. One dip did not reach the threshold, so one gap is twice the period. Your check_period function has to allow for that.*
 
