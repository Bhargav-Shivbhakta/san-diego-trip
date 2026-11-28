# San Diego County Road Trip · 2 days from SDSU

A single-page trip app for a 2-day San Diego County road trip (Sat Nov 28 2026). It starts and ends at SDSU each day, and the food stops are vegetarian and alcohol-free.

**Live site:** open `index.html` in any browser, or publish it with GitHub Pages (steps below).

## What's inside

```
san-diego-trip/
├── index.html              ← the whole app (map, timeline, lists, near-me). Open this.
├── .nojekyll               ← tells GitHub Pages to serve files as-is
├── README.md
├── data/
│   ├── places.json         ← all 381 places with status, hours, parking, coordinates
│   ├── places.csv          ← same, opens in Excel / Google Sheets
│   └── source-lists/       ← your original city lists (JSON / CSV / HTML) for reference
└── src/                    ← source used to build index.html (only needed to edit)
    ├── app.html            ← UI + scheduling engine
    ├── data.js             ← my original plan + Oceanside + Day 2
    ├── carlsbad.js, inland.js, coast.js, more.js   ← your city lists, converted
    ├── gen_*.py            ← scripts that convert your lists into the .js files
    └── build.py            ← inlines everything into one index.html
```

## Cities and lists included

Oceanside · Carlsbad · Escondido · San Marcos · Encinitas & Leucadia · Cardiff · Solana Beach · Del Mar · Torrey Pines · Carmel Valley. Day 2 covers Potato Chip Rock, Julian and Anza-Borrego.

Every place keeps your status:

| Status | Meaning in the app |
|---|---|
| ✅ Going | In the timeline, with a time slot |
| 🤔 Maybe | Your "unchecked" items, plus my suggestions. One tap adds it |
| ✕ Rejected | Your "excluded" items. They can be restored |
| ⛔ Closed / n/a | Closed, wrong day or sold out, with the reason shown |

Places that appear on more than one list are shown only once:
- Annie's Canyon (Cardiff + Solana)
- Torrey Pines State Beach (Del Mar + Torrey Pines)
- Gliderport, Grange Garden and Self-Realization Fellowship gardens (also on my original list)

## Features

- **Timeline with real times.** Each stop gets a start time based on drive time, opening hours, sunset and visit length. Warnings show when a place opens later (⏰), is closed by then (⛔), or the stop falls after dark.
- **Map.** Numbered route plus ⭐ markers for my original plan stops, so none get lost. Dashed dots show Maybe places.
- **📍 Near me.** Uses your phone's GPS, or any stop you pick, to list everything nearby with distances in m/km and mi plus walk/drive time. Filter by Going, Maybe, Rejected or Closed, and add with one tap.
- **"Want to do something nearby?"** A dropdown under every stop listing nearby Maybe/Rejected/Closed places with distances and an "＋ Add here" button.
- **Pick-one groups.** Brunch, coffee, dessert and dinner choices collapse into one stop with choice chips.
- **▶ Live mode.** Tap "Mark done" as you go and the rest of the day re-times from right now.
- **Move between days.** 📅 moves a stop to Day 1 or Day 2 and slots it next to the closest stop.
- Drag to reorder, Undo, Reset, Copy plan as text (for the group chat), and a What's next button.
- Your changes are saved in the browser on that phone.

## Photos

Photos load live from the internet: the image link from your list, then Wikimedia Commons, then a web image search thumbnail. They show on the real website (GitHub Pages, or a phone browser). **They do not show in previews that block outside images**, such as some chat or file previewers. Each photo has a credit link.

## Publish on GitHub Pages (5 minutes)

1. Go to <https://github.com/new>. Name the repo `san-diego-trip`, make it **Public**, then click **Create repository**.
2. Click **uploading an existing file**. Drag in **everything inside** this folder (`index.html`, `.nojekyll`, `README.md`, `data/`, `src/`), then click **Commit changes**.
   *Tip: `.nojekyll` is a hidden file. On a Mac press `Cmd+Shift+.` in Finder to see it. It's optional.*
3. Open **Settings → Pages**. Under "Build and deployment", choose **Deploy from a branch**, branch `main`, folder `/ (root)`, then **Save**.
4. After about a minute, the site is at `https://<your-username>.github.io/san-diego-trip/`. Share that link with the group.

## Editing the plan later

The easiest way is in the app itself: add, remove, restore, drag, move day.

To change the data for everyone, edit the files in `src/`, then run:

```bash
cd src
python3 build.py   # writes a new index.html
```

`build.py` expects the Leaflet and SortableJS library files at the paths listed at its top. Download them from npm (`leaflet@1.9.4`, `sortablejs@1.15.6`) and update the paths.

## Important checks for Nov 28

- **Queen Califia** is open 9 AM–2 PM only, and closes after rain.
- **Lightscape** needs an evening ticket (Nov 28 was reported sold out).
- **Mudd House mug class** runs 10:30 AM–noon only and must be booked.
- **Free Flight bird sanctuary** needs a reservation.
- **Torrey Pines Reserve trails** are closed for construction; the beach is open.
- **Los Peñasquitos Canyon** has 2026 wildfire trail closures, so call the rangers first.
- **One Paseo tree lighting** runs 5:30–7:30 PM.
- **Pacifica Del Mar** has announced a December closing, so check it's still open.
- Hours on the lists are regular published hours. Thanksgiving weekend can differ.

Map data © OpenStreetMap contributors, tiles © CARTO. Photos © their credited authors (Wikimedia Commons / original sites).
