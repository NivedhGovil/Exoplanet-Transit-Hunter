# Journal


## 29 November, 2026 (3.5hrs)

I went through the physics behind the project. The notes I made is in ```Notes.md```

I tested my knowldge with 3 questions: 
* **Exercise 0.1: A bigger planet.** A planet twice as wide as the Earth (radius 12,742 km) crosses the Sun. How deep is the dip, in parts per million? ```336 ppm```
 
*  **Exercise 0.2: A closer orbit.** A planet orbits a star like the Sun at 0.1 AU. What is its period in days? What is its chance of transiting for an observer placed at random? How long does a transit through the middle last, in hours and in 30-minute steps? Will check_period always see 3 dips in a 66.6-day record? ```11.54 days, 4.65%, 4hrs, 8 steps, Yes```
 
* **Exercise 0.3: One bad value.** Five measurements: 4, 6, 5, 5, 30. Work out the mean, the median, the MAD and the noise (1.4826 × MAD).```10, 5, 1, 1.4826```
 
* **Exercise 0.4: Signal-to-noise.** A star shows 3 dips, each 3 points long and 2 × noise deep. What is its signal-to-noise? ```6```

**Think about it**
 
1. Transit searches find many planets that orbit close to their stars.
   * These planets are very close, which increases the probability, as the probability is defined as the radius of the star divided by the square of the orbital radius, whole squared.   Also, the orbital period is less, so more transits can be done in a given amount of time. 
2. Your program will never find a planet like the Earth in this data.
     * Three dips need to be within a period of 33 days, but the Earth has a period of 365 days, so it will not be possible.
 
### Think about it
 
1. Transit searches find many planets that orbit close to their stars. Give two reasons from this chapter.
2. Your program will never find a planet like the Earth in this data. Explain why in two sentences.


I then applied my newly learnt knowledge to understand the flux graph. I coded ```outputs/first-look/first-look.py```. I revised concepts of Matplotlib, csv and Pathlib to plot graphs comparing the step with the flux, which is saved in ```outputs/first-look/flux.png```

Observations: 
a non-exoplanet star (that is, label 1) usually has continuous, straight, irregular flux noise and irregular dips. Some are high, some are low, but exoplanet stars usually have varying flux, and their dips are sometimes moderately irregular. They repeat at a period of time. 




