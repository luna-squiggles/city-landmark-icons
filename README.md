# City Landmark Icons

A set of 60 SVG line icons, each depicting a landmark associated with one city, with a dataset that links each icon to its city, country codes and coordinates.

![Contact sheet of the 60 icons](sheet.png)

## Contents

| Path | Description |
|---|---|
| `icons/` | One SVG file per city |
| `cities.json` | City names, country codes, coordinates, landmarks and icon paths |
| `STYLE.md` | Drawing specification |
| `tools/check.py` | Validation script and contact sheet generator |

## Specification

Each icon has a 64 by 64 view box and a uniform stroke width of 2.5. Strokes use `currentColor` and therefore inherit the surrounding text colour when the SVG is placed inline. The icons are intended to remain legible at 28 pixels. The full specification is given in [STYLE.md](STYLE.md).

Entries in `cities.json` take the following form:

```json
{ "id": "london", "name": "London", "countries": ["GB"], "latitude": 51.5074, "longitude": -0.1278, "landmark": "Elizabeth Tower (Big Ben)", "icon": "icons/london.svg" }
```

The coordinates can be used to select the icon nearest to a given location.

## Use on iOS

Replace `currentColor` with `#000000`, then add the files to an asset catalogue as template images with "Preserve Vector Data" enabled.

## Contributing

New icons should follow [STYLE.md](STYLE.md). Add the drawing to `icons/` and a corresponding entry to `cities.json`, then run:

    python3 tools/check.py sheet.png

The script validates each icon and regenerates the contact sheet, which requires Google Chrome on macOS. Changes may be submitted as a pull request.

## Provenance and limitations

The icons were generated with Claude and were not traced from existing artwork. Forms are simplified for small sizes, and some landmarks, including those for Oslo, Manchester and Lagos, are difficult to identify without a label. Improved drawings are welcome.

## Licence

Released under the [MIT licence](LICENSE).
