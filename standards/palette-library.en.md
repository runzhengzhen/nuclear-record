# 🎨 Nuclear Record palette library

[简体中文](palette-library.md) · **English**

The library contains 21 palettes for different purposes: visual references, categories, count scales, binned maps and scatterplots. Choose according to the meaning of the data, then the colors.

[Machine-readable parameters](../toolkit/assets/palette-library.json) include color values, color spaces, order and intended use. References and credits are recorded in [palette evidence](../docs/palette-evidence.json).

![The 21 palettes, numbered to match the English table below; image labels are in Chinese](../toolkit/assets/palette-atlas.svg)

The [master color inventory](../toolkit/assets/observed-master-colors.json) records original object colors for precise comparison. Object counts and their order do not define separate palettes.

## 🧭 Choosing a palette

- Categorical colors distinguish groups, count scales express magnitude, and binned maps use actual thresholds. These roles are not interchangeable.
- Permanent and thematic exhibitions share a 1–5 count scale. The eight-color term palettes do not have monotonically changing lightness and should not be used as continuous count scales.
- Reference images are inspiration, not instructions to apply every color to every chart. Set category order according to the current legend.
- Preserve CMYK values and their color space. A formula without a color profile is not an exact RGB conversion.
- Check RGB contrast, text legibility and the final output.

## 🌈 Palette directory

Numbers match the preview above. The Chinese name identifies the same entry in the parameter file; technical IDs and color values are shared by both language versions.

| No. | Palette | Chinese name | Use |
|---|---|---|---|
| 01 | Dunhuang Six | 敦煌六色 | A visual reference to adapt to the current chart. |
| 02 | Cream Six | 奶油六色 | Six distinct categories in a type-composition chart. |
| 03 | Mist Blue & Rose | 雾蓝玫瑰 | Blue–pink comparisons and accent colors. |
| 04 | Rose Five | 玫瑰五阶 | Binned maps of museum exhibition locations. |
| 05 | Mist Blue Five | 雾蓝五阶 | Binned maps of archaeological museums by province. |
| 06 | Meadow Seven | 原野七色 | An alternative seven-category composition palette. |
| 07 | Harvest Seven | 秋实七色 | Base colors for seven categories in a composition chart. |
| 08 | Wild Rose Five | 蔷薇五阶 | Counts of 1–5 per segment on a shared scale; darker means more. |
| 09 | Indigo Five | 靛蓝五阶 | Counts of 1–5 per segment on a shared scale; darker means more. |
| 10 | Navy & Ochre Red | 藏蓝赭红 | Comparing two groups of material. |
| 11 | Coastal Four | 海岸四色 | Four categories; category definitions do not transfer automatically. |
| 12 | Autumn Six | 秋日六色 | Topic categories and network diagrams. |
| 13 | Terracotta Five | 赤陶五阶 | Binned heatmaps; define thresholds for the current data. |
| 14 | Celadon Eight | 青瓷八色 | Distinguishing terms within a group; order is not a count scale. |
| 15 | Coral Eight | 珊瑚八色 | Distinguishing another group of terms; lightness is not monotonic. |
| 16 | Pine & Amber | 松绿琥珀 | Frequency categories. |
| 17 | Autumn Pines | 松林秋色 | Four categories in a two-dimensional classification. |
| 18 | Forest Twilight | 森林暮光 | First appearance, continuation and reappearance. |
| 19 | Sea Mist & Vermilion | 雾海朱砂 | Four colors for composition charts; not automatically a continuous scale. |
| 20 | Slate Blue & Brick Red | 岩蓝砖红 | Three categories in grouped charts. |
| 21 | Blue & Pink Glow | 蓝粉微光 | Main colors, dark accents and neutral points for two-domain scatterplots. |

New palettes should state their purpose, color space and source. Reordering the same colors or slightly adjusting gridlines does not create a new palette.
