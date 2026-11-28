# Danish Port Freight Atlas

An interactive analysis of freight volumes reported by major Danish seaports. Choose 2019–2025 and one of three cargo categories. Compare ports, view a port’s annual history, and export the selected records.

[Open the live atlas](https://ehsan-ch.github.io/danish-port-freight-atlas/)

In 2025, Statistics Denmark reported **85.0 million tonnes** of goods through the major ports, including **9.27 million tonnes of goods in containers**. Aarhus handled **6.58 million tonnes** in the container category. The three largest named ports accounted for **97.1%** of container cargo weight among the five ports with complete data for that category. The equivalent share was **89.4%** among six ports in 2019. The reporting sets differ across those years.

## Method

- Use Statistics Denmark table SKIB72. Retain the 2019–2025 full calendar years, both directions combined (RET 1184), and all goods, goods in containers and goods transported by ferries (GODS 100, 970 and 1002 respectively). Values are in thousands of tonnes. The container category measures cargo weight and cannot be converted to a container count from these data.
- Sum the four quarterly observations only when all four are present. For named ports also require a complete positive annual all-goods value. The provider notes that missing or zero entries across a year can mark a port outside major-port reporting. A reported zero in a chosen cargo series is preserved when the named port passes this check.
- The separately published major-port total is retained as provided, summed by year. Top-three share divides the three largest complete values by the sum of all complete individual ports. This denominator can differ from the aggregate because of reporting availability and source rounding. The reporting panel changes, so concentration changes are descriptive and do not isolate fixed-port trends.
- A port identifies the table's reporting unit. The outcomes describe quantities handled, and do not track a shipment across two domestic ports.

## Reproduce and cite

With Python 3.12 run `python build.py` and `python -m unittest -v`. The project needs no external dependencies. Open `index.html` directly.

Data source: [Statistics Denmark, Statbank SKIB72](https://www.statbank.dk/SKIB72). Downloaded 28 November 2026. The frozen payload reports a revision timestamp of 24 November 2026 at 07:00 UTC. `data/metadata.json` is the English table metadata. `data/freight.json` is the legacy JSON-stat payload from `https://api.statbank.dk/v1/data/SKIB72/JSONSTAT` with `lang=en`, `HAVN=*`, `RET=1184`, `GODS=100,970,1002` and the 28 explicit quarterly codes `2019K1` through `2025K4`. Data are attributed to Statistics Denmark under its [open data terms and CC BY 4.0](https://www.dst.dk/en/Statistik/hjaelp-til-statistikbanken/api). The MIT license applies to code.
