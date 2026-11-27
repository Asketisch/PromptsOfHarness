Crops a region from a full-resolution static image and returns a magnified view. Coordinates are integers normalized from 0 to 1000 against the displayed image, with (0,0) at top-left and (1000,1000) at bottom-right. Use this when text, numbers, lines, or other details are too small to inspect confidently. You may call it repeatedly; coordinates always refer to the original full-resolution image, never to a previously returned view.

---

## 描述 1

Absolute path to a static PNG, JPEG, or WebP image.

## 描述 2

Left edge in normalized image coordinates.

## 描述 3

Top edge in normalized image coordinates.

## 描述 4

Right edge in normalized image coordinates.

## 描述 5

Bottom edge in normalized image coordinates.
