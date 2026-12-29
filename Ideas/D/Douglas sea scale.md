---
type: idea
words: 271
sources: 3
source: "https://en.wikipedia.org/w/index.php?oldid=1382381658"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-10-28
made: build.py
aliases:
  - "Douglas sea scale"
---

# Douglas sea scale

The **Douglas sea scale** is a scale which measures the [[Wave height|height]] of the [[Wind wave|waves]] and also measures the swell of the sea. The scale is very simple to follow and is expressed in one of 10 degrees.

## The scale

The Douglas sea scale, also called the "international sea and swell scale", was devised in 1921 by Captain H. P. Douglas, who later became vice admiral Sir Percy Douglas and hydrographer of the Royal Navy. Its purpose is to estimate the roughness of the sea for navigation. The scale has two codes: one code is for estimating the [[Sea state|sea state]], the other code is for describing the swell of the sea.

### State of the sea (wind sea)

The Degree (D) value has an almost linear dependence on the square root of the average wave Height (H) above, i.e., . Using linear regression on the table above, the coefficients can be calculated for the low Height values and for the high Height values . Then the Degree can be approximated as the average between the low and high estimations, i.e.:where [.] is the optional rounding to the closest integer value. Without the rounding to integer, the root mean square error of this approximation is: .

### Wave length and height classification

**Wavelength**
- Short wave 100 m –
- Average wave 100–200 m
- Long wave 201 m +

**Wave height**
- Low wave 2 m –
- Moderate wave 2–4 m
- High wave 4.01 m +

## See also

- Beaufort scale
- Fujita scale
- Saffir–Simpson hurricane scale
- [[Sea state]]
- [[Significant wave height]]
- TORRO scale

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

- Beaches and Coastal Geology, Springer US: <https://doi.org/10.1007/0-387-30843-1>
- National Meteorological Library and Archive Factsheet 6 — The Beaufort Scale, Met Office: <https://www.metoffice.gov.uk/binaries/content/assets/metofficegovuk/pdf/research/library-and-archive/library/publications/factsheets/factsheet_6-the-beaufort-scale_2023.pdf>
- EuroWEATHER - Douglas scale, www.eurometeo.com: <http://www.eurometeo.com/english/read/doc_douglas>

---
Text from Wikipedia, "Douglas sea scale", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1382381658), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
