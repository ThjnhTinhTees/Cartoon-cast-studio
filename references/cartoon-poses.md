# Cartoon shoes and step pose

The new options are optional. Existing scenes retain their original shoes and faces.

## Shoes

Set `shoes: true` on a pose to draw outlined shoes with soles and laces.
To choose colors, pass `shoes: {upper:'#a06c53', sole:'#e1b48a', laces:'#714838'}`.
The option also works with `stand` and `goer` because they pass additional pose properties through.

## Bent step

Use `stepPose` for a held, bent-knee pose in the 3/4 view.

```js
const k = 1;
const P = stepPose({c: 'clerk', x: 380, g: 640, k, side: 1});
man(P, k, 640);
```

`c` is a loaded cast ID, `x` is the horizontal position, `g` is the floor,
and `k` is the scale passed to `man`. Use `side: -1` to lift the other foot.
The helper sets the face to `surprised`, an alias for the existing shock drawing.
Override it with `face: 'smile'` or another supported face.

This is a held pose. For continuous walking, keep using `goer` with distance
linked to the character's position.
