# City Landmark Icons

One landmark for each of 60 cities, drawn as matching line icons, with a list that says which icon belongs to which city.

![All 60 icons](sheet.png)

## Use them

- `icons/<city>.svg`: 64 by 64, one 2.5 line, `currentColor`, so they take the colour of the text around them.
- `cities.json`: for each city, its name, country codes, latitude and longitude, landmark and icon file. Use the coordinates to find the nearest city to a place.

```json
{ "id": "london", "name": "London", "countries": ["GB"], "latitude": 51.5074, "longitude": -0.1278, "landmark": "Elizabeth Tower (Big Ben)", "icon": "icons/london.svg" }
```

For iOS, put the SVGs in an asset catalog as template images with "Preserve Vector Data" on. Replace `currentColor` with `#000000` first.

## Add a city

1. Read [STYLE.md](STYLE.md).
2. Add the city to `cities.json` and its icon to `icons/`.
3. Run `python3 tools/check.py sheet.png`, look at the sheet, and open a pull request.

## Good to know

The icons were drawn with AI (Claude), from scratch rather than traced, and simplified to read at small sizes. A few are hard to recognise without a label, such as Oslo, Manchester and Lagos. Better drawings are welcome.

## Licence

[MIT](LICENSE)
