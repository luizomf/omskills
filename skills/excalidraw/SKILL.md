---
name: excalidraw
description:
  Creates and edits clear, editable Excalidraw diagrams from text, a visual
  base, or an existing scene.
disable-model-invocation: true
---

# Excalidraw

Create or edit an Excalidraw scene and keep it editable.

**Source.** Edit the target diagram when one is given. For a new diagram, start
from the supplied base scene, or else the bundled
[`assets/diagram-base.excalidraw`](./assets/diagram-base.excalidraw). The
base only seeds new scenes: leave an existing target without it, and leave the
bundled file unchanged, since every future diagram starts from it.

1. **Read the scene.** Parse the full JSON (for wrapped formats, find the scene
   inside the wrapper). Keep unknown top-level data, `appState`, `files` and
   every element outside the requested edit.
2. **Plan.** Turn the request into a few nodes, relationships, groups and a
   reading order. Reuse the target's spacing and styles; for new elements take
   defaults from the base's `appState.currentItem*`. Fewer, larger elements
   with direct labels.
3. **Build.** Follow [REFERENCE.md](./REFERENCE.md) for the element schema.
   Unique stable IDs; keep existing IDs. Labels are text elements bound to
   their container: the text's `containerId` points to the shape or arrow,
   and the container lists the text in `boundElements` (arrow labels too, not
   loose text beside the arrow). Connected arrows set `startBinding` and
   `endBinding`, and both shapes list the arrow. Every binding is reciprocal
   and points to a live element.
4. **Lay out.** No overlaps, clear gaps, labels inside containers, arrows whose
   direction is obvious. Back-to-front order: regions, shapes, bound text,
   connectors, connector labels, annotations.
5. **Write** in the target's format (or the requested one for a new scene),
   never rasterized.
6. **Verify** by parsing the output: unique IDs, live references, reciprocal
   bindings both ways, every requested concept present. Render and look at it
   when you can; otherwise say the check was structural only.
