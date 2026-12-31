# 🏎️ f1-fantasy

![Status](https://img.shields.io/badge/Status-Available-green)
![License](https://img.shields.io/badge/License-MIT-blue)
![Format](https://img.shields.io/badge/Format-JSON-orange)
![Stack](https://img.shields.io/badge/Stack-Python-yellow)
![Last updated](https://img.shields.io/github/last-commit/mzafram2001/f1-fantasy?label=Last%20update)
[![Update F1 Fantasy data](https://github.com/mzafram2001/f1-fantasy/actions/workflows/get_round_data.yml/badge.svg)](https://github.com/mzafram2001/f1-fantasy/actions/workflows/get_round_data.yml)

An open-source, automated historical dataset of F1 Fantasy statistics.

This repository automatically fetches, cleans, and structures official F1 Fantasy data after every Grand Prix weekend. Providing points breakdowns, value fluctuations, selection trends, and constructor stats for analytics, machine learning and data visualization.

## 📂 Repository structure

```text
f1-fantasy/
│
├── .github/
│   ├── workflows/
│   │   └── get_round_data.yml
│   │
│   └── FUNDING.yml
│
├── data/
│   ├── 2023/
│   │   ├── round_01.json
│   │   ├── round_02.json
│   │   └── ...
│   │
│   ├── 2024/
│   │   ├── round_01.json
│   │   ├── round_02.json
│   │   └── ...
│   │
│   └── ...
│
├── scripts/
│   ├── get_round_data.py
│   ├── meta_utils.py
│   ├── update_readme.py
│   └── validate_data.py
│
├── src/
│   ├── circuits/
│   │   ├── black-outline/
│   │   │   ├── austin.svg
│   │   │   ├── bahrain.svg
│   │   │   └── ...
│   │   │ 
│   │   └── white-outline/
│   │       ├── austin.svg
│   │       ├── bahrain.svg
│   │       └── ...
│   │
│   ├── constructors/
│   │   ├── alf-2023.svg
│   │   ├── alp-2023.svg
│   │   └── ...
│   │
│   └── drivers/
│       ├── alb-wil-2023.svg
│       ├── ant-mer-2026.svg
│       └── ...
│
├── AUTHORS.md
├── LICENSE.md
└── README.md
```

## 📊 Data schema

Each round file (`data/{season}/round_{id}.json`) follows a standardized JSON schema divided into **Meta**, **Drivers**, and **Teams**.

### `Meta`

| Attribute | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `Id` | `String` | Unique round identifier (`{season}_{round}`) | `"2026_12"` |
| `Season` | `Integer` | Championship season year | `2026` |
| `Race_Id` | `Integer` | Official round number within the season | `12` |
| `Event_Name` | `String` | Official Grand Prix name | `"Dutch Grand Prix"` |
| `Is_Sprint` | `Boolean` | Whether the weekend includes a Sprint session | `true` |
| `Circuit` | `Object` | Circuit metadata (`Id`, `City`, `Country_Code`, `Country_Name`, `Svg_Path`) | `{"Id": "zandvoort", ...}` |
| `Start_Times` | `Object` | Session UTC timestamps (`Qualifying`, `Sprint_Qualifying`, `Sprint`, `Race`) | `{"Race": "2026-08-23T13:00:00Z", ...}` |
| `Generated_At` | `String` | ISO-8601 timestamp of when the file was generated | `"2026-11-18T10:01:13.873807"` |

### `Drivers` & `Teams`

Both driver and team arrays share standardized attributes:

| Attribute | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `Driver_Name` / `Team_Name` | `String` | Display name of the driver or team | `"K. Antonelli"` / `"Mercedes"` |
| `Driver_Code` / `Team_Code` | `String` | Three-letter shorthand identifier (TLA) | `"ANT"` / `"MER"` |
| `Team_Name` *(Drivers only)* | `String` | Constructor associated with the driver | `"Mercedes"` |
| `Team_Code` *(Drivers only)* | `String` | Three-letter code of the driver's constructor | `"MER"` |
| `Round_Fantasy_Points` | `Float` | Total fantasy points scored in the current round | `55.0` |
| `Season_Fantasy_Points` | `Float` | Total cumulative fantasy points scored up to this round | `305.0` |
| `Selected_Percentage` | `Float` | Player selection rate across fantasy teams | `0.33` *(33%)* |
| `Value` | `Float` | Current asset price for the round (in \$M) | `24.7` |
| `Qualifying_Points` | `Float` | Fantasy points earned in qualifying | `10.0` |
| `Sprint_Points` | `Float` | Fantasy points earned in sprint | `0.0` |
| `Race_Points` | `Float` | Fantasy points earned in race | `45.0` |

## 💻 Data results

<!-- SEASONS_SUMMARY_START -->
<details open>
<summary><b>🏎️ 2026 Season — Round 23 · Abu Dhabi Grand Prix</b> <picture><source media='(prefers-color-scheme: dark)' srcset='src/circuits/white-outline/yas-marina.svg'><source media='(prefers-color-scheme: light)' srcset='src/circuits/black-outline/yas-marina.svg'><img src='src/circuits/black-outline/yas-marina.svg' width='56' height='40' align='center'></picture></summary>

#### 👤 Drivers Standings

| Driver | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/drivers/ant-mer-2026.svg' width='44' height='32' align='center'> | 889.0 pts | $28.0M | 37% |
| <img src='src/drivers/ver-red-2026.svg' width='44' height='32' align='center'> | 774.0 pts | $29.7M | 22% |
| <img src='src/drivers/ham-fer-2026.svg' width='44' height='32' align='center'> | 614.0 pts | $25.5M | 18% |
| <img src='src/drivers/lec-fer-2026.svg' width='44' height='32' align='center'> | 564.0 pts | $24.8M | 25% |
| <img src='src/drivers/rus-mer-2026.svg' width='44' height='32' align='center'> | 553.0 pts | $27.2M | 21% |
| <img src='src/drivers/nor-mcl-2026.svg' width='44' height='32' align='center'> | 521.0 pts | $26.6M | 9% |
| <img src='src/drivers/pia-mcl-2026.svg' width='44' height='32' align='center'> | 423.0 pts | $23.1M | 9% |
| <img src='src/drivers/had-red-2026.svg' width='44' height='32' align='center'> | 289.0 pts | $16.9M | 28% |
| <img src='src/drivers/law-vrb-2026.svg' width='44' height='32' align='center'> | 287.0 pts | $12.1M | 28% |
| <img src='src/drivers/gas-alp-2026.svg' width='44' height='32' align='center'> | 179.0 pts | $9.6M | 21% |
| <img src='src/drivers/sai-wil-2026.svg' width='44' height='32' align='center'> | 162.0 pts | $8.6M | 22% |
| <img src='src/drivers/col-alp-2026.svg' width='44' height='32' align='center'> | 148.0 pts | $8.2M | 20% |
| <img src='src/drivers/bor-aud-2026.svg' width='44' height='32' align='center'> | 112.0 pts | $7.6M | 33% |
| <img src='src/drivers/lin-vrb-2026.svg' width='44' height='32' align='center'> | 110.0 pts | $8.2M | 43% |
| <img src='src/drivers/bea-haa-2026.svg' width='44' height='32' align='center'> | 94.0 pts | $5.0M | 52% |
| <img src='src/drivers/hul-aud-2026.svg' width='44' height='32' align='center'> | 74.0 pts | $7.2M | 33% |
| <img src='src/drivers/per-cad-2026.svg' width='44' height='32' align='center'> | 38.0 pts | $3.0M | 21% |
| <img src='src/drivers/alo-ast-2026.svg' width='44' height='32' align='center'> | 29.0 pts | $3.6M | 10% |
| <img src='src/drivers/cam-haa-2026.svg' width='44' height='32' align='center'> | 13.0 pts | $4.2M | 1% |
| <img src='src/drivers/alb-wil-2026.svg' width='44' height='32' align='center'> | -3.0 pts | $3.2M | 11% |
| <img src='src/drivers/bot-cad-2026.svg' width='44' height='32' align='center'> | -149.0 pts | $3.0M | 19% |
| <img src='src/drivers/str-ast-2026.svg' width='44' height='32' align='center'> | -174.0 pts | $3.0M | 4% |

#### 🏢 Constructors Standings

| Team | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/constructors/mer-2026.svg' width='44' height='32' align='center'> | 1795.0 pts | $34.0M | 36% |
| <img src='src/constructors/fer-2026.svg' width='44' height='32' align='center'> | 1459.0 pts | $29.7M | 39% |
| <img src='src/constructors/red-2026.svg' width='44' height='32' align='center'> | 1305.0 pts | $34.0M | 9% |
| <img src='src/constructors/mcl-2026.svg' width='44' height='32' align='center'> | 1232.0 pts | $33.9M | 10% |
| <img src='src/constructors/vrb-2026.svg' width='44' height='32' align='center'> | 682.0 pts | $19.2M | 33% |
| <img src='src/constructors/alp-2026.svg' width='44' height='32' align='center'> | 489.0 pts | $18.8M | 7% |
| <img src='src/constructors/aud-2026.svg' width='44' height='32' align='center'> | 378.0 pts | $13.4M | 21% |
| <img src='src/constructors/haa-2026.svg' width='44' height='32' align='center'> | 354.0 pts | $11.8M | 23% |
| <img src='src/constructors/wil-2026.svg' width='44' height='32' align='center'> | 295.0 pts | $13.2M | 9% |
| <img src='src/constructors/ast-2026.svg' width='44' height='32' align='center'> | -90.0 pts | $3.0M | 4% |
| <img src='src/constructors/cad-2026.svg' width='44' height='32' align='center'> | -114.0 pts | $3.0M | 9% |

</details>


<details>
<summary><b>🏎️ 2025 Season — Round 24 · Abu Dhabi Grand Prix</b> <picture><source media='(prefers-color-scheme: dark)' srcset='src/circuits/white-outline/yas-marina.svg'><source media='(prefers-color-scheme: light)' srcset='src/circuits/black-outline/yas-marina.svg'><img src='src/circuits/black-outline/yas-marina.svg' width='56' height='40' align='center'></picture></summary>

#### 👤 Drivers Standings

| Driver | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/drivers/ver-red-2025.svg' width='44' height='32' align='center'> | 776.0 pts | $30.1M | 21% |
| <img src='src/drivers/nor-mcl-2025.svg' width='44' height='32' align='center'> | 707.0 pts | $30.3M | 23% |
| <img src='src/drivers/pia-mcl-2025.svg' width='44' height='32' align='center'> | 644.0 pts | $25.1M | 35% |
| <img src='src/drivers/rus-mer-2025.svg' width='44' height='32' align='center'> | 580.0 pts | $23.7M | 12% |
| <img src='src/drivers/lec-fer-2025.svg' width='44' height='32' align='center'> | 407.0 pts | $23.0M | 14% |
| <img src='src/drivers/ham-fer-2025.svg' width='44' height='32' align='center'> | 391.0 pts | $21.9M | 11% |
| <img src='src/drivers/ant-mer-2025.svg' width='44' height='32' align='center'> | 311.0 pts | $18.1M | 21% |
| <img src='src/drivers/bea-haa-2025.svg' width='44' height='32' align='center'> | 206.0 pts | $9.3M | 43% |
| <img src='src/drivers/alb-wil-2025.svg' width='44' height='32' align='center'> | 198.0 pts | $12.6M | 27% |
| <img src='src/drivers/tsu-red-2025.svg' width='44' height='32' align='center'> | 183.0 pts | $11.4M | 6% |
| <img src='src/drivers/oco-haa-2025.svg' width='44' height='32' align='center'> | 177.0 pts | $7.9M | 22% |
| <img src='src/drivers/hul-kck-2025.svg' width='44' height='32' align='center'> | 147.0 pts | $5.0M | 32% |
| <img src='src/drivers/str-ast-2025.svg' width='44' height='32' align='center'> | 146.0 pts | $6.7M | 10% |
| <img src='src/drivers/sai-wil-2025.svg' width='44' height='32' align='center'> | 130.0 pts | $7.7M | 44% |
| <img src='src/drivers/had-vrb-2025.svg' width='44' height='32' align='center'> | 111.0 pts | $6.9M | 56% |
| <img src='src/drivers/law-vrb-2025.svg' width='44' height='32' align='center'> | 64.0 pts | $5.9M | 12% |
| <img src='src/drivers/gas-alp-2025.svg' width='44' height='32' align='center'> | 58.0 pts | $6.5M | 20% |
| <img src='src/drivers/alo-ast-2025.svg' width='44' height='32' align='center'> | 58.0 pts | $4.7M | 38% |
| <img src='src/drivers/bor-kck-2025.svg' width='44' height='32' align='center'> | 53.0 pts | $5.5M | 24% |
| <img src='src/drivers/col-alp-2025.svg' width='44' height='32' align='center'> | 8.0 pts | $4.5M | 10% |

#### 🏢 Constructors Standings

| Team | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/constructors/mcl-2025.svg' width='44' height='32' align='center'> | 1744.0 pts | $36.1M | 38% |
| <img src='src/constructors/red-2025.svg' width='44' height='32' align='center'> | 1227.0 pts | $31.1M | 11% |
| <img src='src/constructors/mer-2025.svg' width='44' height='32' align='center'> | 1185.0 pts | $28.4M | 19% |
| <img src='src/constructors/fer-2025.svg' width='44' height='32' align='center'> | 1145.0 pts | $31.8M | 18% |
| <img src='src/constructors/wil-2025.svg' width='44' height='32' align='center'> | 490.0 pts | $19.5M | 25% |
| <img src='src/constructors/haa-2025.svg' width='44' height='32' align='center'> | 482.0 pts | $15.6M | 18% |
| <img src='src/constructors/vrb-2025.svg' width='44' height='32' align='center'> | 462.0 pts | $16.2M | 27% |
| <img src='src/constructors/ast-2025.svg' width='44' height='32' align='center'> | 344.0 pts | $10.3M | 16% |
| <img src='src/constructors/kck-2025.svg' width='44' height='32' align='center'> | 307.0 pts | $8.7M | 15% |
| <img src='src/constructors/alp-2025.svg' width='44' height='32' align='center'> | 165.0 pts | $10.1M | 11% |

</details>


<details>
<summary><b>🏎️ 2024 Season — Round 24 · Abu Dhabi Grand Prix</b> <picture><source media='(prefers-color-scheme: dark)' srcset='src/circuits/white-outline/yas-marina.svg'><source media='(prefers-color-scheme: light)' srcset='src/circuits/black-outline/yas-marina.svg'><img src='src/circuits/black-outline/yas-marina.svg' width='56' height='40' align='center'></picture></summary>

#### 👤 Drivers Standings

| Driver | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/drivers/ver-red-2024.svg' width='44' height='32' align='center'> | 754.0 pts | $32.3M | 36% |
| <img src='src/drivers/nor-mcl-2024.svg' width='44' height='32' align='center'> | 695.0 pts | $27.5M | 30% |
| <img src='src/drivers/lec-fer-2024.svg' width='44' height='32' align='center'> | 684.0 pts | $26.1M | 31% |
| <img src='src/drivers/pia-mcl-2024.svg' width='44' height='32' align='center'> | 584.0 pts | $25.7M | 19% |
| <img src='src/drivers/sai-fer-2024.svg' width='44' height='32' align='center'> | 504.0 pts | $24.4M | 19% |
| <img src='src/drivers/ham-mer-2024.svg' width='44' height='32' align='center'> | 495.0 pts | $25.8M | 15% |
| <img src='src/drivers/rus-mer-2024.svg' width='44' height='32' align='center'> | 455.0 pts | $23.2M | 13% |
| <img src='src/drivers/per-red-2024.svg' width='44' height='32' align='center'> | 319.0 pts | $23.2M | 8% |
| <img src='src/drivers/alo-ast-2024.svg' width='44' height='32' align='center'> | 173.0 pts | $15.3M | 28% |
| <img src='src/drivers/mag-haa-2024.svg' width='44' height='32' align='center'> | 165.0 pts | $14.3M | 18% |
| <img src='src/drivers/zho-kck-2024.svg' width='44' height='32' align='center'> | 105.0 pts | $9.6M | 16% |
| <img src='src/drivers/gas-alp-2024.svg' width='44' height='32' align='center'> | 92.0 pts | $11.8M | 27% |
| <img src='src/drivers/str-ast-2024.svg' width='44' height='32' align='center'> | 87.0 pts | $14.3M | 11% |
| <img src='src/drivers/hul-haa-2024.svg' width='44' height='32' align='center'> | 86.0 pts | $11.8M | 34% |
| <img src='src/drivers/tsu-vrb-2024.svg' width='44' height='32' align='center'> | 69.0 pts | $11.9M | 33% |
| <img src='src/drivers/bot-kck-2024.svg' width='44' height='32' align='center'> | 46.0 pts | $7.1M | 28% |
| <img src='src/drivers/law-vrb-2024.svg' width='44' height='32' align='center'> | 35.0 pts | $10.9M | 5% |
| <img src='src/drivers/doo-alp-2024.svg' width='44' height='32' align='center'> | 8.0 pts | $10.9M | 1% |
| <img src='src/drivers/col-wil-2024.svg' width='44' height='32' align='center'> | 7.0 pts | $7.4M | 19% |
| <img src='src/drivers/alb-wil-2024.svg' width='44' height='32' align='center'> | -9.0 pts | $8.6M | 48% |

#### 🏢 Constructors Standings

| Team | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/constructors/mcl-2024.svg' width='44' height='32' align='center'> | 1506.0 pts | $27.0M | 27% |
| <img src='src/constructors/red-2024.svg' width='44' height='32' align='center'> | 1421.0 pts | $29.7M | 22% |
| <img src='src/constructors/fer-2024.svg' width='44' height='32' align='center'> | 1414.0 pts | $25.3M | 37% |
| <img src='src/constructors/mer-2024.svg' width='44' height='32' align='center'> | 1146.0 pts | $25.1M | 15% |
| <img src='src/constructors/ast-2024.svg' width='44' height='32' align='center'> | 395.0 pts | $14.4M | 18% |
| <img src='src/constructors/haa-2024.svg' width='44' height='32' align='center'> | 356.0 pts | $12.2M | 16% |
| <img src='src/constructors/alp-2024.svg' width='44' height='32' align='center'> | 316.0 pts | $12.1M | 8% |
| <img src='src/constructors/vrb-2024.svg' width='44' height='32' align='center'> | 296.0 pts | $12.9M | 27% |
| <img src='src/constructors/kck-2024.svg' width='44' height='32' align='center'> | 179.0 pts | $7.5M | 8% |
| <img src='src/constructors/wil-2024.svg' width='44' height='32' align='center'> | 56.0 pts | $6.1M | 22% |

</details>


<details>
<summary><b>🏎️ 2023 Season — Round 22 · Abu Dhabi Grand Prix</b> <picture><source media='(prefers-color-scheme: dark)' srcset='src/circuits/white-outline/yas-marina.svg'><source media='(prefers-color-scheme: light)' srcset='src/circuits/black-outline/yas-marina.svg'><img src='src/circuits/black-outline/yas-marina.svg' width='56' height='40' align='center'></picture></summary>

#### 👤 Drivers Standings

| Driver | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/drivers/ver-red-2023.svg' width='44' height='32' align='center'> | 1014.0 pts | $30.0M | 65% |
| <img src='src/drivers/per-red-2023.svg' width='44' height='32' align='center'> | 579.0 pts | $20.8M | 43% |
| <img src='src/drivers/ham-mer-2023.svg' width='44' height='32' align='center'> | 506.0 pts | $25.3M | 18% |
| <img src='src/drivers/nor-mcl-2023.svg' width='44' height='32' align='center'> | 438.0 pts | $19.8M | 25% |
| <img src='src/drivers/alo-ast-2023.svg' width='44' height='32' align='center'> | 403.0 pts | $15.8M | 77% |
| <img src='src/drivers/sai-fer-2023.svg' width='44' height='32' align='center'> | 394.0 pts | $20.4M | 23% |
| <img src='src/drivers/rus-mer-2023.svg' width='44' height='32' align='center'> | 384.0 pts | $20.2M | 20% |
| <img src='src/drivers/lec-fer-2023.svg' width='44' height='32' align='center'> | 335.0 pts | $23.5M | 28% |
| <img src='src/drivers/pia-mcl-2023.svg' width='44' height='32' align='center'> | 279.0 pts | $15.4M | 17% |
| <img src='src/drivers/str-ast-2023.svg' width='44' height='32' align='center'> | 231.0 pts | $14.0M | 26% |
| <img src='src/drivers/gas-alp-2023.svg' width='44' height='32' align='center'> | 230.0 pts | $14.5M | 28% |
| <img src='src/drivers/tsu-alt-2023.svg' width='44' height='32' align='center'> | 160.0 pts | $9.4M | 10% |
| <img src='src/drivers/zho-alf-2023.svg' width='44' height='32' align='center'> | 135.0 pts | $7.7M | 16% |
| <img src='src/drivers/alb-wil-2023.svg' width='44' height='32' align='center'> | 126.0 pts | $11.3M | 13% |
| <img src='src/drivers/oco-alp-2023.svg' width='44' height='32' align='center'> | 120.0 pts | $13.5M | 10% |
| <img src='src/drivers/mag-haa-2023.svg' width='44' height='32' align='center'> | 89.0 pts | $9.6M | 13% |
| <img src='src/drivers/hul-haa-2023.svg' width='44' height='32' align='center'> | 59.0 pts | $6.2M | 23% |
| <img src='src/drivers/ric-alt-2023.svg' width='44' height='32' align='center'> | 49.0 pts | $5.5M | 12% |
| <img src='src/drivers/bot-alf-2023.svg' width='44' height='32' align='center'> | 43.0 pts | $9.6M | 18% |
| <img src='src/drivers/sar-wil-2023.svg' width='44' height='32' align='center'> | 3.0 pts | $5.8M | 8% |

#### 🏢 Constructors Standings

| Team | Total fantasy pts | Value | Selected % |
| :--- | :--- | :--- | :--- |
| <img src='src/constructors/red-2023.svg' width='44' height='32' align='center'> | 1847.0 pts | $29.7M | 56% |
| <img src='src/constructors/mer-2023.svg' width='44' height='32' align='center'> | 1060.0 pts | $26.0M | 13% |
| <img src='src/constructors/fer-2023.svg' width='44' height='32' align='center'> | 1007.0 pts | $25.0M | 23% |
| <img src='src/constructors/mcl-2023.svg' width='44' height='32' align='center'> | 899.0 pts | $17.1M | 15% |
| <img src='src/constructors/ast-2023.svg' width='44' height='32' align='center'> | 757.0 pts | $13.4M | 68% |
| <img src='src/constructors/alp-2023.svg' width='44' height='32' align='center'> | 467.0 pts | $14.2M | 9% |
| <img src='src/constructors/alt-2023.svg' width='44' height='32' align='center'> | 312.0 pts | $8.7M | 2% |
| <img src='src/constructors/alf-2023.svg' width='44' height='32' align='center'> | 222.0 pts | $6.6M | 5% |
| <img src='src/constructors/haa-2023.svg' width='44' height='32' align='center'> | 215.0 pts | $7.2M | 4% |
| <img src='src/constructors/wil-2023.svg' width='44' height='32' align='center'> | 171.0 pts | $7.8M | 3% |

</details>

<!-- SEASONS_SUMMARY_END -->

## ⚡ Quick start

```python
import pandas as pd

# Load round data directly from GitHub
url = "[https://raw.githubusercontent.com/mzafram2001/f1-fantasy/main/data/2026/round_11.json](https://raw.githubusercontent.com/mzafram2001/f1-fantasy/main/data/2026/round_11.json)"
data = pd.read_json(url, typ="series")

# Convert Drivers into a Pandas DataFrame
df_drivers = pd.DataFrame(data["Drivers"])
print(df_drivers.sort_values(by="Season_Fantasy_Points", ascending=False).head())
```

---

> [!IMPORTANT]
> **Data sources & credits:**
>
> * Fantasy stats fetched via [`skelmis-f1-fantasy`](https://pypi.org/project/skelmis-f1-fantasy/).
> * Season schedules, session UTC times, and circuit metadata powered by [`jolpica-f1`](https://github.com/jolpica/jolpica-f1).
> * Circuit SVG layouts sourced from [`TracingInsights/f1db`](https://github.com/TracingInsights/f1db).

> [!CAUTION]
> **Disclaimer:** Data is collected from public sources. This repository is for educational and research purposes only.

> [!TIP]
> **Want to help?**
> ⭐ Do you like this project? If you find this data useful, please give it a star! It helps me keep updating it.
>
> ☕ If this dataset saves you time in your analysis, you can also [buy me a coffee on Ko-fi](https://ko-fi.com/mzm0102).
<br>
<!-- LAST_CHECKED_START -->Last checked: 2026-12-31<!-- LAST_CHECKED_END -->
