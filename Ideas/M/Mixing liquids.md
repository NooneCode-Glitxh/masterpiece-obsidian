---
type: idea
words: 1286
sources: 4
source: "https://en.wikipedia.org/w/index.php?oldid=1393669937"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-12-28
made: build.py
aliases:
  - "Mixing liquids"
---

# Mixing liquids

**Mixing liquids** occurs when two miscible liquids are stirred together, as when we stir milk into tea or coffee. Liquids mix when rivers meet the sea, as fresh water mixes with salt water, and mixing liquids together is a common process in chemical engineering. Miscible liquids here means the liquids ultimately mix to form a single liquid, as milk and tea do, but oil and water do not. For example, when salt water mixes with fresh, we start off with some regions of the liquid that have high concentrations of salt (the regions that come from the salt water) while other regions of the liquid have very low concentrations of salt. At the end of mixing, the concentration of salt is everywhere the same, and less than that in the original salt water, and higher than that in the fresh water. This smoothing out of the concentrations of salt is done by a combination of [[Fluid dynamics|flow]] of the salt water into the fresh, and diffusion of the salt ions in the mixing solutions.

Mixing of fresh and salt water occurs in the natural environment, in river estuaries, and is possible energy source: blue energy. Mixing liquids is a key process in the chemical industry.

## Mixing is due to a combination of flow and diffusion

Diffusion is what ultimately makes the final solution uniform. But diffusion of even a salt ion or small molecule or salt ion across distances even of centimetres takes a day. This is too slow. And over distances of metres and above diffusion is even slower. But flow can mix in sheets and tendrils of one liquid into another. For example, see the image of the solution of blue dye mixing into water. Flow has created tendrils of blue that are less than a millimetre across. Once flow has done this, diffusion only needs to take the blue dye molecules out of the flow-created tendrils and into the surrounding water. This diffusion over sub-millimetre distances is much faster. The combination of flow and diffusion mixes much faster than diffusion alone.

The flow of liquids is characterised by the Reynolds number, Re. Large volumes of fast flowing liquids result in values of the Reynolds number much larger than one, and there the flow patterns are complex and can be chaotic. Then flow alone can drive much of the mixing, as in turbulent or chaotic mixing.

The other limit is small volumes of slow moving, viscous liquids. There the Reynolds number is much smaller. When it is much less than one, the flow is Stokes flow. Stokes flow is reversible, so cannot mix without diffusion. To summarise, when mixing large volumes of rapidly flowing liquids, much of the mixing can be done by the complex flow patterns generated. While for smaller volumes the simpler flows may be inefficient at driving mixing.

The flow may be driven by stirring (either e.g. with a spoon or in industrial reactor), pouring or via pumping. But if the mixing liquids have different properties, this can also drive flow. For example, salt and fresh water different mass densities and this drives convection flows. All molecules in liquids diffuse.

### Diffusion typically dominates mixing over small distances, flow dominates over larger distances

The Batchelor lengthscale typically separates the small distances over which concentration variations smooth out due to diffusion, and the larger distances over which molecules are moved by flow of the liquid. For a region of the liquid which is shearing at a rate , and for molecules diffusing with a diffusion constant the Batchelor lengthscale is

so for molecules or ions diffusing with a diffusion constant , stirred at shear rate of , the Batchelor scale a few tens of micrometres. So over distances larger than tens of micrometres, flow dominates transport of the molecules, while diffusion dominates over smaller distances.

## Simple model for mixing of miscible liquids: lamella and the Ranz transformation

Mixing is in general due to a complex entangled combination of flow and diffusion. However, a simple model stirring one miscible liquid into another is as follows. Consider a sheet (lamella) of one of the liquids, that has an initial thickness of - along the axis. This is a model of mixing in the sense that we assume that stirring of liquid 1 into liquid 2, results in long thin sheets of liquid 1 flowing into liquid 2. We then consider one sheet of liquid 1 surrounded by liquid 2, and ask: How long does it take for a combination of diffusion and flow to greatly reduce concentration gradients of a molecule with diffusion constant ?

A simple model flow is elongational flow of the lamella, and then . Then

which is derived just below. This implies that the mixing time will never be very far from the inverse of the elongational shear rate: , although if is very large, it may be an order of magnitude larger. This is the central prediction of the simple model. As the diffusion constant appears in the logarithm, the mixing time is rather insensitive to the value of the diffusion constant, and so is not much larger for large slow diffusing objects such as colloids or the emulsion droplets in milk, than it is for small salt ions or molecules.

For example, if the initial mixing flows create a sheet of width 1 mm and the diffusion constant , then stirring to give an elongational shear rate of , results in a mixing time of around 4 s. Note that in 4 s, the elongational flow stretches the sheet so that it thins by a factor of 50, from 1 mm to 20 μm. This greatly reduces the distance the molecules need to diffuse to make the concentration uniform. It is worth noting that as compares flow and diffusion, it is type of Péclet number.

### Ranz transformation

Here we show how the Ranz transformation works for our chosen simple geometry of a sheet in elongational flow. We assume that we have a single lamella that is much longer than it is thick. Then the advection-diffusion equation for the concentration of simplifies to

where is the local flow speed along the axis. The concentration starts out highly non-uniform, e.g. much higher in the sheet of liquid 1, than in the surrounding liquid 2.

The Ranz transformation simplifies the advection-diffusion equation by transforming to coordinates, that are for elongational flow of the sheet of liquid 1 in liquid 2:

Here is a rescaled spatial coordinate along the axis, that as elongational flow stretches the sheet along and thins it along , compensates for this thinning along , so that, for example, a point with an initial coordinate remains at that value. The coordinate is a rescaled time.

We then coordinate transform to a concentration function , using calculus' chain rule:

as the time derivatives of the transformed coordinates are easily obtained from their derivatives. Similarly, for the space derivative

as is not a function of - see its definition above. We need the second space derivative, for the diffusion term, it is

If we now substitute into the original advection-diffusion equation

in terms of the transformed variables , so the second terms on each side cancel and we have

a simple diffusion equation (in one dimension), in the transformed coordinates and . So if we invert the expression for to get one for time

then the expression for the mixing time is just obtained by inserting the timescale for diffusion across the initial lamella width , which is . This is the standard timescale for diffusion across a distance , which we can use for , as in these time units we have just a standard diffusion constant.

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

- Mixing Versus Stirring: <https://www.annualreviews.org/doi/10.1146/annurev-fluid-010518-040306>
- TURBULENT MIXING: <https://www.annualreviews.org/doi/10.1146/annurev.fluid.36.050802.122015>
- How a “pinch of salt” can tune chaotic mixing of colloidal suspensions: <https://pubs.rsc.org/sm/article/10/27/4795-4799/457672>
- Applications of a stretch model to mixing, diffusion, and reaction in laminar and turbulent flows: <https://aiche.onlinelibrary.wiley.com/doi/10.1002/aic.690250105>

---
Text from Wikipedia, "Mixing liquids", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1393669937), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
