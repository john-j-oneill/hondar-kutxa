# Fact files

`games/<GAME>/facts/*.jsonl` holds one JSON object per line, so scripts can check it.

```json
{"id":"score-04","what":"points for a ball in the high goal","value":3,"unit":"points","says":"Each ball in the high goal at the end of the match earns 3 points.","kind":"text","page":12,"ref":"Table 5-1","quote":"High goal 3"}
```

(That example is made up.)

| Field | Meaning |
|---|---|
| `id` | File prefix and number: `score-`, `match-`, `robot-` or `field-`. Never reused. |
| `what` | Names the thing. **Never include the value**: a second reader is given this without the answer. |
| `value`, `unit` | One number or short answer. Use `""` for no unit. Use the manual's own unit, and don't convert. |
| `says` | One plain sentence, including any condition, exception or penalty. |
| `kind` | `text` if the page's text says it, `figure` if you had to look at the picture. |
| `page` | PDF page number, as in the file name `p012.txt`. |
| `ref` | Rule number, figure, table or section. |
| `quote` | For `text`: 3 to 25 words copied exactly from the page, enough to support `value`. For `figure`: the label as drawn. |

One fact per line. Split "18 by 24 by 29" into three facts.

If a rule in your pages doesn't matter to a robot designer, don't drop it silently:

```json
{"skip":"G101","why":"About eye protection for people, not the robot"}
```
