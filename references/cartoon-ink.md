# Cartoon ink

For a new character, add `"cartoon_ink": true` to its entry in `people.json`.
The option uses a flat, rounded head and six outlined expressions. It works
with both the 3/4 and side views. Existing cast images are unchanged.

```json
{
  "may_cartoon": {
    "like": "clerk",
    "cartoon_ink": true,
    "headk": 1.2,
    "shirt": "#55bba5",
    "hair": "#875537",
    "hat": null
  }
}
```

Run the usual `python painter/draw.py <film> <film>/people.json` command.
Use a new character ID to keep previous drawings. The default is
`cartoon_ink: false`. The runtime shoe option is documented in
`references/cartoon-poses.md`.
