---
type: idea
words: 349
sources: 1
source: "https://en.wikipedia.org/w/index.php?oldid=1315843822"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2025-10-09
made: build.py
aliases:
  - "Trajectory (fluid mechanics)"
---

# Trajectory (fluid mechanics)

In fluid mechanics, meteorology (weather) and oceanography, a **trajectory** traces the motion of a single point, often called a [[Fluid parcel|parcel]], in the flow.

Trajectories are useful for tracking atmospheric contaminants, such as smoke plumes, and as constituents to Lagrangian simulations, such as contour advection or semi-Lagrangian schemes.

Suppose we have a time-varying flow field, . The motion of a fluid parcel, or trajectory, is given by the following system of ordinary differential equations:

While the equation looks simple, there are at least three concerns when attempting to solve it numerically. The first is the integration scheme. This is typically a Runge-Kutta, although others can be useful as well, such as a leapfrog. The second is the method of determining the velocity vector, at a given position, , and time, *t*. Normally, it is not known at all positions and times, therefore some method of interpolation is required. If the velocities are gridded in space and time, then bilinear, trilinear or higher-dimensional linear interpolation is appropriate. Bicubic, tricubic, etc., interpolation is used as well, but is probably not worth the extra computational overhead.

Velocity fields can be determined by measurement, e.g. from weather balloons, from numerical models or especially from a combination of the two, e.g. assimilation models.

The final concern is metric corrections. These are necessary for geophysical fluid flows on a spherical Earth. The differential equations for tracing a two-dimensional, atmospheric trajectory in longitude-latitude coordinates are as follows:

where, and are, respectively, the longitude and latitude in radians, *r* is the radius of the Earth, *u* is the zonal wind and *v* is the meridional wind.

One problem with this formulation is the polar singularity: notice how the denominator in the first equation goes to zero when the latitude is 90 degrees—plus or minus. One means of overcoming this is to use a locally Cartesian coordinate system close to the poles. Another is to perform the integration on a pair of Azimuthal equidistant projections—one for the N. Hemisphere and one for the S. Hemisphere.

Trajectories can be validated by balloons in the atmosphere and buoys in the ocean.

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- Numerical Recipes in C: the Art of Scientific Computing, Cambridge University Press: <https://archive.org/details/numericalrecipes00pres_0>

---
Text from Wikipedia, "Trajectory (fluid mechanics)", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1315843822), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
