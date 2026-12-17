# Where this lives in Onshape

Document **FTC ServoSwerve**: `https://cad.onshape.com/documents/ad19ade7c9992a06461c1741/w/a80da799503deb7c0c531c4a`

| What | Element id |
|---|---|
| Feature Studio "Swervo" (`featurescript/SwervoModule.fs`; the repo copy is the master, Onshape's first two lines are its own) | `6014b7c857955983772abd78` |
| Part Studio "Swervo" (the robot: modules, baskets, sleds, hub hat) | `d79bdfeefb1430f68bcc22bb` |
| Part Studio "Maurice" (modules + the Maurice) | `ce6dc617fccadb393ba45090` |
| Part Studio "Swero-Print" (a module, laid out for printing) | `c0a05a8a2de2c9729a0cba3b` |
| Part Studio "Coupon-Print" (the test coupons) | `f10e56f6db265d8251ef61a1` |

REST API (v10), with the API key saved as a network secret for `cad.onshape.com` on the cloud environment:
push with `POST /featurestudios/d/{d}/w/{w}/e/{fs}` (`contents`, `serializationVersion`, `sourceMicroversion` from a
`GET` of the same), then check `featureStates` from `GET /partstudios/d/{d}/w/{w}/e/{ps}/features` in all four Part
Studios.

`tools/onshape_push.py` does the push and the check in one go.

**API budget.** The Education plan allows 2500 API calls a year (from 27 September). A push and its check
cost about 6: the post, every Part Studio's feature states, and the leftover-parts check in the Maurice
(`--only`, `--all-parts` change that). `tools/.onshape_calls.log` counts each run's calls. Check geometry
in one FeatureScript evaluation per change (many probe points in one call), and render only when a
picture answers something the probes can't.

**Which Part Studios to check after a push:** only those the change can reach. A change inside the Maurice
feature alone (its own code and the `MAURICE` constants) → `--only Maurice`. Anything shared (the modules,
the baskets, helpers, `FRAME` and the other constants) reaches the Maurice too (its Part Studio has the
modules in it) and the print layouts, so → all four.

**Who looks at the model:** John checks most changes in Onshape anyway, so lean on him for the visual check
and a look at fit. After a push, the cheap check (does every affected feature regenerate, any leftover
parts) is enough by default. Probe or render only when a question needs a number or a view he can't
easily give, and then tell him exactly what to look at instead where that will do.
