# Design

How each project was worked out. The sizes of every part are in [models.md](models.md).

## The clamp

![The drawing of the clamp: the base from above and the end, the cap, one bush and one bolt, all with their sizes](../drawings/clamp.webp)

### The size that was not there

The printed drawing never says how far the edge of the base is from the start of the first round seat. The end view cannot be drawn without it. The numbers around it give the answer. The centre of the seat is 17.5 mm from the edge and its radius is 7.5 mm, which leaves 10 mm.

![The end of the base with its sizes. The missing 10 mm is at the top left and the dovetail is underneath](../drawings/clamp-base-end.webp)

### The dovetail

The groove is 45 mm wide at its mouth and wider 5 mm further in. A rail of the same shape can slide along it and cannot drop out.

![The base from below, with the dovetail groove running from front to back](../images/clamp-under.webp)

### What I added

Two things are not on the printed drawing. There is a rubber washer under each bolt head, to seal the hole and keep water out. Every bolt also has a real thread. A smooth pin would work its way loose.

## The crosshead

![The drawing of the crosshead: the body from the side and the end, the rod end, the keep plate, the bearing, a nut and a bolt](../drawings/crosshead.webp)

### One shape out of two

The body looks like a block with pieces cut off. Building it that way does not work. It is easier to describe as two solids: the side view pulled one way and the end view pulled the other. The body is what they share, which is what the intersect tool keeps.

```mermaid
flowchart LR
    S[Side view, pulled across] --> I{Keep what both share}
    E[End view, pulled along] --> I
    I --> B[Body]
```

Both solids have to be complete and in the right place first. Mine were not, the first few times.

![The body on its own: a rounded top, a slot for the bearing, two bolt holes and a wide foot](../images/crosshead-body.webp)

### Threads

A thread is a small shape swept along a helix, a line that climbs in a spiral. If the shape is slightly too big for the spiral, the turns run into each other and the solid breaks. The nuts are cut with the same thread as the bolts, 0.2 mm larger all round so that one can turn in the other.

![A nut beside its bolt and washer. The thread shows on the bolt and inside the nut](../images/crosshead-nut.webp)

The washers here are galvanised steel. These bolts are much bigger. A washer here has to spread the load and resist rust.

## The hairdryer

![The drawing of the hairdryer: the plug, the fans, the grills, both halves of the body and the handle](../drawings/hairdryer.webp)

### The body

A clamp is straight edges and right angles. A hairdryer is all curves and they made no sense to me flat. I drew it in 2D and 3D at the same time, which made both easier.

The front is a loft: seven circles about 32 mm apart with a skin stretched over them. The back is the same idea with four. Both are then hollowed out, with a hole in the back half for the handle.

![Both halves of the body and the handle from below, all hollow, with the hole where the handle fits](../images/hairdryer-shells.webp)

### Inside it

There is a fan and a grill at each end. The bars let the air through and keep fingers and hair away from the blades.

![From the left: the front grill, the front fan, the back fan and the back grill](../images/hairdryer-fans.webp)
