# Style

One landmark per city, drawn as a simple line icon that is recognisable at 28 pixels.

- 64 by 64 viewBox. Keep the drawing inside 4 to 60, sitting on a common baseline at y = 56, and centred.
- Root element, exactly: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">`, then `<title>Landmark name, City</title>`.
- Lines only, all 2.5 wide. No fills, except a tiny dot with `fill="currentColor"` where one is needed.
- Keep at least 3 units of space between parallel lines, or they merge when small.
- 4 to 12 shapes. Draw the silhouette first, then only the two or three details that make it that building and no other.
- No `style`, `class`, `transform`, text, hex colours, gradients or filters. Under 2.5 KB.
- Draw from what the building looks like. Don't trace or copy anybody else's icon.
