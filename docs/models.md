# Models

Everything is in millimetres. Each folder in [`models/`](../models) has the same things in it:

| File | What it is for |
| --- | --- |
| `<name>.step` | The whole assembly with its parts named and coloured. Open this one in a CAD program |
| `<name>-together.stl` | The assembly as it is used. GitHub can turn it around |
| `<name>-apart.stl` | The same parts spread out |
| `parts/` | Every part on its own, as STEP and STL |

## Which file to open

| Program | 3D model | Flat drawing |
| --- | --- | --- |
| Fusion, SolidWorks, Onshape, FreeCAD | `.step` | `.dxf` |
| AutoCAD on Windows | `.step`, with the `IMPORT` command | `.dxf` |
| AutoCAD on a Mac | It does not read STEP | `.dxf` |
| A 3D printer's program | `.stl` | |

The DXF files are in [`drawings/`](../drawings). The sizes are real AutoCAD dimensions, not loose numbers. Fusion brings in the lines and leaves out the sizes and the words. Keep the picture of the drawing open beside it.

## The parts

Sizes are width, depth and height as the part sits in the assembly.

### Clamp

| Part | How many | Overall size | Main sizes |
| --- | --- | --- | --- |
| [base](../models/clamp/parts/base.step) | 1 | 90 x 40 x 25 | Six 4.5 mm holes 15 mm deep, two 7.5 mm radius seats 35 mm apart |
| [cap](../models/clamp/parts/cap.step) | 1 | 70 x 40 x 11.5 | The same six holes right through |
| [bush](../models/clamp/parts/bush.step) | 2 | 20 x 45 x 20 | 11 mm bore, 15 mm body, 20 mm flange 5 mm thick |
| [bolt](../models/clamp/parts/bolt.step) | 6 | 8.1 x 7 x 29 | 25 mm long under a 4 mm head, 7 mm across the flats |
| [washer](../models/clamp/parts/washer.step) | 6 | 9 x 9 x 0.8 | 4.8 mm hole |

### Crosshead

| Part | How many | Overall size | Main sizes |
| --- | --- | --- | --- |
| [body](../models/crosshead/parts/body.step) | 1 | 210 x 115 x 310 | Two 30 mm holes 150 mm apart, 40 mm radius slot 165 mm above the foot |
| [bearing](../models/crosshead/parts/bearing.step) | 1 | 98 x 105 x 96 | 65 mm bore, 80 mm between two 12.5 mm flanges |
| [keep-plate](../models/crosshead/parts/keep-plate.step) | 1 | 35 x 80 x 220 | Two 30 mm holes 150 mm apart |
| [rod-end](../models/crosshead/parts/rod-end.step) | 1 | 110 x 80 x 220 | 60 mm rod 75 mm long, 45 by 8 mm slot for the body |
| [bolt](../models/crosshead/parts/bolt.step) | 2 | 230 x 45 x 45 | M30 with a 3.5 mm pitch, 210 mm long under the head |
| [nut](../models/crosshead/parts/nut.step) | 2 | 35 x 60 x 69.3 | 60 mm across the flats, tapped to match the bolt |
| [washer](../models/crosshead/parts/washer.step) | 2 | 4 x 52 x 52 | 30.8 mm hole |

### Hairdryer

| Part | How many | Overall size | Main sizes |
| --- | --- | --- | --- |
| [body-front](../models/hairdryer/parts/body-front.step) | 1 | 190.1 x 107.5 x 107.5 | Hollow, from 25 to 53.7 mm radius |
| [body-back](../models/hairdryer/parts/body-back.step) | 1 | 115 x 110 x 110 | Hollow, down to 35 mm radius at the back |
| [handle](../models/hairdryer/parts/handle.step) | 1 | 46.4 x 39 x 130.5 | Hollow and curved, 30 mm across in the middle |
| [front-fan](../models/hairdryer/parts/front-fan.step) | 1 | 5 x 50 x 49 | 25 mm radius, seven blades |
| [back-fan](../models/hairdryer/parts/back-fan.step) | 1 | 19 x 70 x 69 | 35 mm radius, seven blades |
| [front-grill](../models/hairdryer/parts/front-grill.step) | 1 | 10 x 47.4 x 47.4 | Bars across a 42.2 mm circle |
| [back-grill](../models/hairdryer/parts/back-grill.step) | 1 | 10 x 67.5 x 67.5 | Bars held by a thin rim |
| [speed-switch](../models/hairdryer/parts/speed-switch.step) | 1 | 20 x 20 x 20 | 10 mm radius |
| [heat-button](../models/hairdryer/parts/heat-button.step) | 2 | 10.5 x 10 x 10.5 | One for hot and one for cold |
| [plug](../models/hairdryer/parts/plug.step) and [plug-pins](../models/hairdryer/parts/plug-pins.step) | 1 | 42.8 x 45 x 27 | A UK plug |
| [cable](../models/hairdryer/parts/cable.step) | 1 | 189.3 x 61.9 x 54.2 | 9.8 mm thick |

## What the drawings do not say

A flat drawing leaves some things out. I chose these when I rebuilt the models:

- **Clamp:** the size of the washers and the pitch of the thread, which is 0.8 mm.
- **Crosshead:** the size of the washers and the 3.5 mm pitch, which is the standard one for M30.
- **Hairdryer:** the thickness of the walls, which is 1.25 mm for the body and 1.5 mm for the handle. Also the rims around the grills, the angle of the blades and where the buttons sit.
- **The cable** is short so that the plug fits in the picture. The real one is over a metre long.

> [!IMPORTANT]
> Nothing here has been made in metal or plastic. Check the fits before you cut or print anything. The bolts are exactly the size of their holes and a real hole needs a little room.

## How the files were checked

Each file was opened again after it was saved and measured from the start:

- Every part is a closed solid with the volume and size it was built with.
- The clamp has six 4.5 mm holes through the cap and six in the base that stop at 15 mm.
- The crosshead has two 30 mm holes in each of its three main parts and one 65 mm bore.
- No two parts of an assembly cut into each other.
- Every STL file is watertight and its volume is within 2% of the part's.
- The bolts are as long as they are drawn: 25 mm for the clamp and 210 mm for the crosshead.
