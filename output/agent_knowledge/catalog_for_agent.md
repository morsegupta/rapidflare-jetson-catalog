# NVIDIA Jetson / IGX product catalog (agent knowledge)

Built by a deterministic pipeline (no LLM) from 20 datasheet PDFs. Same data as `jetson_catalog.xlsx`.

How to read this file:
- One section per product. The spec table lists every row of the datasheet's spec table, verbatim, with its source file and page.
- Values marked `(summary)` come from the summary paragraph (regex), not from the spec table.
- Mode `super` is the datasheet's "Super mode" figure; `base` is the normal figure.
- If an attribute is not listed for a product, the datasheet does not state it. Do not assume 0 or No.
- INT8 TOPS, FP4 TFLOPS and FP32 TFLOPS are different measures; never compare them directly.
- Check the Compatibility and QA flags sections before recommending a product.

## Products (20)

### Blox - MX1010-1

- Product ID: ai-blox-blox-mx1010-1
- Category: Partner System
- Manufacturer: AI Blox
- Platform: Jetson
- Lifecycle: not stated
- Source file: AI_Blox_Blox_MX1010_1_datasheet.pdf
- Summary: AI Blox BLOX edge AI system; supported Jetson families: Jetson Nano; cooling: Fanless.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| PoE | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| HDMI | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| mPCIe | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| CAN Bus | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| M.2 Slot | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| SIM Slot | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| USB Ports | 1 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Digital IO | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| SD/TF Card | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| CAN Port Count | 1 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Ethernet Ports | 1 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Mini-PCIe Slot Count | 1 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Digital I/O Channels (Total) | 12 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Max Ethernet Speed | 1GbE | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Power Input | 12–24 V | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Onboard Storage | 16 GB | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Cooling | Fanless | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Max Operating Temp (device) | 60 °C | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Min Operating Temp (device) | -25 °C | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Manufacturer | AI Blox | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Product Line | BLOX | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Marketplace Listings | NVIDIA Jetson Marketplace | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Partner Programs | NVIDIA Jetson Partner Network | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Certifications | CE | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Weight | 700 g | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| IP Rating | IP67 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Shock Rating | EN 60068-2-6/EN 60068-2-27 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Dimensions | 115 × 41 × 227.2 mm | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Vibration Rating | EN 60068-2-6/EN 60068-2-27 | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 0.236 TFLOPS | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| WiFi/Bluetooth | Yes | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Cellular | 4G/LTE | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| Compute Module Families | Jetson Nano | base | AI_Blox_Blox_MX1010_1_datasheet.pdf | 2 |

### AIB-MN33-S1

- Product ID: aetina-aib-mn33-s1
- Category: Partner System
- Manufacturer: Aetina
- Platform: Jetson
- Lifecycle: Active
- Source file: Aetina_AIB_MN33_S1_datasheet.pdf
- Summary: Aetina Mini Series palm-sized carrier board + Jetson Orin NX 8GB (Super Mode) platform, 117 TOPS, 1x GbE + 2x GbE PoE PSE (802.3af, 30W total), 2x 4-lane MIPI CSI-2, HDMI 2.0, 3x USB Type-A + OTG Type-C, CAN FD, RS-232/422/485, 7x GPIO, M.2 B/E/M-key with 128GB NVMe, 12-24 VDC, -25 to +80 °C.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| PoE | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| HDMI | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| CAN Bus | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| M.2 Slot | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| M.2 Slots (Key / Size) | B-key 3052, E-key 2230, M-key 2242 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| SIM Slot | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| USB Ports | 4 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Digital IO | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Serial COM | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| MIPI Camera Inputs | 2 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| M.2 Slot Count | 3 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| CAN Port Count | 1 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Ethernet Ports | 3 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| PoE Port Count | 2 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Digital I/O Channels (Total) | 7 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Serial Port Count | 1 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Max Ethernet Speed | 1GbE | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| PoE Standard | 802.3af | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Power Input | 12–24 V | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| PoE Total Power Budget (W) | 30 W | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Max Power Consumption | 78 W | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Memory | 8 GB | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Onboard Storage | 128 GB | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Max Operating Temp (device) | 80 °C | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Min Operating Temp (device) | -25 °C | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Operating Temp Condition | Depends on power mode | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Manufacturer | Aetina | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Product Line | Mini Series | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Lifecycle Status | Active | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| SDK Support | JetPack 6.2 | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Partner Programs | NVIDIA Jetson Partner Network | base | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| Certifications | CE, FCC Class A, UKCA | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Weight | 164 g | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Shock Rating | 10 G, IEC 60068-2-27, half sine, 11 ms duration | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Dimensions | 128 × 96.75 × 27.44 mm | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Vibration Rating | 1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Max AI Performance (TOPS) | 70 TOPS | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Max FP32 TFLOPS | 1.56 TFLOPS | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Max AI Performance, Super mode (TOPS) | 117 TOPS | super | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Max FP32 TFLOPS, Super mode | 2.4 TFLOPS | super | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| WiFi/Bluetooth | Yes | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Cellular | 5G | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Compute Modules | Jetson Orin NX 8GB | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Compute Platforms | NVIDIA Jetson | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Compute Module Families | Jetson Orin NX | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| Humidity Rating | 95% @ 40°C (104°F) (non-condensing) | base | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |

### IGX Orin 700

- Product ID: nvidia-igx-orin-700
- Category: Board Kit
- Manufacturer: NVIDIA
- Platform: IGX
- Lifecycle: not stated
- Source file: NVIDIA_IGX_Orin_700_datasheet.pdf
- Summary: IGX Orin MicroATX board kit with dGPU support, functional safety, integrated dual 100Gb/s ConnectX-7 and BMC; up to 1705 TOPS, 64GB LPDDR5 with ECC, up to 125 W without dGPU, 10-year lifecycle (until 2033).

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Memory | 64 GB | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| CPU Cores | 12 | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Tensor Cores | 64 | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,048 | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Device Type | Board Kit | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 1,705 TOPS | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA IGX | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| Compute Module Families | IGX Orin | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| power_note (summary) | up to 125 W without dGPU | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| lifecycle_until (summary) | 2033 | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| notes_flags (summary) | with ECC; with dGPU support; without dGPU; functional safety; dual 100Gb/s ConnectX-7; 10-year lifecycle (until 2033) | base | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |

### IGX T5000

- Product ID: nvidia-igx-t5000
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: IGX
- Lifecycle: not stated
- Source file: NVIDIA_IGX_T5000_datasheet.pdf
- Summary: IGX Thor system-on-module (P/N 900-23834-0080-000) for custom carrier boards with optional functional safety; a separate SKU from Jetson T5000 (P/N 900-13834-0080-001) but form-factor and pin-compatible with it. 2070 FP4 TFLOPS (sparse), 2560-core Blackwell GPU, 14-core Neoverse-V3AE, 128GB LPDDR5X, 4x 25GbE, 699-pin B2B, 40-130 W; no dGPU support (use IGX T7000).

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 40–130 W | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Memory | 128 GB | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Memory Type | LPDDR5X | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 273 | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| CPU Cores | 14 | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,560 | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| GPU Architecture | Blackwell | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Max FP4 AI Performance (TFLOPS) | 2,070 TFLOPS | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA IGX | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| Compute Module Families | IGX Thor | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| part_numbers (summary) | 900-23834-0080-000; 900-13834-0080-001 | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| cpu_model (summary) | Neoverse-V3AE | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |
| notes_flags (summary) | no dGPU support; optional functional safety; pin-compatible | base | NVIDIA_IGX_T5000_datasheet.pdf | 1 |

### IGX Thor Developer Kit Mini

- Product ID: nvidia-igx-thor-developer-kit-mini
- Category: Developer Kit
- Manufacturer: NVIDIA
- Platform: IGX
- Lifecycle: not stated
- Source file: NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf
- Summary: Compact IGX Thor development kit for robotic safety built on the IGX T5000 module; 2070 FP4 TFLOPS (sparse), 128GB LPDDR5X, QSFP28 4x25GbE, 5GbE RJ45, Wi-Fi 6E, safety MCU, 40-130 W. Size 243.19 x 112.40 x 56.88 mm (height includes feet, carrier board, module and thermal solution).

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| SFP/QSFP Ports | 1 | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Max Ethernet Speed | 25GbE | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Power Envelope | 40–130 W | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Memory | 128 GB | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Memory Type | LPDDR5X | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 273 | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| CPU Cores | 14 | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,560 | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| GPU Architecture | Blackwell | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Device Type | Developer Kit | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Dimensions | 243.19 × 112.4 × 56.88 mm | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Max FP4 AI Performance (TFLOPS) | 2,070 TFLOPS | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA IGX | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| Compute Module Families | IGX Thor | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| notes_flags (summary) | safety MCU; QSFP28 4x25GbE; Wi-Fi 6E | base | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |

### Jetson AGX Orin 32GB

- Product ID: nvidia-jetson-agx-orin-32gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf
- Summary: Ampere SoM; up to 200 INT8 TOPS (sparse), 1792 CUDA + 56 Tensor cores, 8-core Cortex-A78AE, 32GB LPDDR5, 15–40W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 15–40 W | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Power Envelope, Super mode | 15–60 W | super | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Memory | 32 GB | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 204.8 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| CPU Cores | 8 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Tensor Cores | 56 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 1,792 | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Module Max TTP Temperature | 80 °C | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 200 TOPS | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| AI Performance Basis | INT8 TOPS (sparse, Base) | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 3.8 TFLOPS | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Max AI Performance, Super mode (TOPS) | 241 TOPS | super | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson AGX Orin | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |
| cpu_model (summary) | Cortex-A78AE | base | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf | 1 |

### Jetson AGX Orin 64GB

- Product ID: nvidia-jetson-agx-orin-64gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf
- Summary: Flagship Ampere SoM; up to 275 INT8 TOPS (sparse), 2048 CUDA + 64 Tensor cores, 12-core Cortex-A78AE, 64GB LPDDR5 (204.8 GB/s), dual NVDLA, 15–60W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 15–60 W | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Memory | 64 GB | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 204.8 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| CPU Cores | 12 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Tensor Cores | 64 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,048 | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Module Max TTP Temperature | 80 °C | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 275 TOPS | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 5.3 TFLOPS | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson AGX Orin | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |
| cpu_model (summary) | Cortex-A78AE | base | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf | 1 |

### Jetson AGX Orin Industrial

- Product ID: nvidia-jetson-agx-orin-industrial
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf
- Summary: Industrial-grade Ampere SoM; up to 248 INT8 TOPS, 2048 CUDA + 64 Tensor cores, 64GB LPDDR5, extended temp, 15–75W; pin-compatible with AGX Orin.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 15–75 W | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Memory | 64 GB | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 204.8 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| CPU Cores | 12 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Tensor Cores | 64 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,048 | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Module Max TTP Temperature | 85 °C | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 248 TOPS | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 4.8 TFLOPS | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| Compute Module Families | Jetson AGX Orin | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |
| notes_flags (summary) | pin-compatible with AGX Orin | base | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf | 1 |

### Jetson AGX Thor T5000

- Product ID: nvidia-jetson-agx-thor-t5000
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf
- Summary: Flagship Blackwell-generation SoM for physical AI/humanoid robotics; up to 2070 FP4 TFLOPS, 128GB LPDDR5X (273 GB/s), PCIe Gen5, 25GbE, dual NVDEC/NVENC, MIG-capable.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 40–130 W | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Memory | 128 GB | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Memory Type | LPDDR5X | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 273 | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| CPU Cores | 14 | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| GPU CUDA Cores | 2,560 | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| GPU Architecture | Blackwell | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Module Max TTP Temperature | 80 °C | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Module Max Junction Temperature | 115 °C | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 1,035 TOPS | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Max FP4 AI Performance (TFLOPS) | 2,070 TFLOPS | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 8.064 TFLOPS | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| Compute Module Families | Jetson Thor | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |
| notes_flags (summary) | MIG-capable; PCIe Gen5 | base | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf | 1 |

### Jetson AGX Xavier 32GB

- Product ID: nvidia-jetson-agx-xavier-32gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf
- Summary: Volta SoM; up to 32 INT8 TOPS, 512 CUDA + 64 Tensor cores, 8-core Carmel, 32GB LPDDR4x, 10–30W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 10–30 W | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Memory | 32 GB | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Memory Type | LPDDR4x | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 136.5 | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| CPU Cores | 8 | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Tensor Cores | 64 | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 512 | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| GPU Architecture | Volta | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Module Max TTP Temperature | 80 °C | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Form Factor | 699-pin B2B (100x87mm) | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 32 TOPS | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 1.41 TFLOPS | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson AGX Xavier | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |
| cpu_model (summary) | Carmel | base | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf | 1 |

### Jetson Nano

- Product ID: nvidia-jetson-nano
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_Nano_datasheet.pdf
- Summary: Entry Maxwell SoM; 472 GFLOPS FP16, 128 CUDA cores, 4-core Cortex-A57, 4GB LPDDR4 (25.6 GB/s), 5–10W; for entry edge AI/IoT.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 5–10 W | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Memory | 4 GB | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Memory Type | LPDDR4 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 25.6 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| CPU Cores | 4 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Tensor Cores | 0 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| NVDLA Engines | 0 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| GPU CUDA Cores | 128 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| GPU Architecture | Maxwell | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Form Factor | 260-pin SO-DIMM (69.6x45mm) | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 0.236 TFLOPS | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| Compute Module Families | Jetson Nano | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| cpu_model (summary) | Cortex-A57 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |
| fp16_perf (summary) | 472 GFLOPS FP16 | base | NVIDIA_Jetson_Nano_datasheet.pdf | 1 |

### Jetson Orin NX 16GB

- Product ID: nvidia-jetson-orin-nx-16gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf
- Summary: Compact Ampere SoM; up to 157 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 8-core Cortex-A78AE, 16GB LPDDR5, 10–40W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 10–25 W | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Power Envelope, Super mode | 10–40 W | super | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Memory | 16 GB | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 102 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Memory Bandwidth, Super mode (GB/s) | 102 | super | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| CPU Cores | 8 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Tensor Cores | 32 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 1,024 | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Module Max Junction Temperature | 105 °C | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Form Factor | 260-pin SO-DIMM (69.6x45mm) | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 100 TOPS | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 1.88 TFLOPS | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Max AI Performance, Super mode (TOPS) | 157 TOPS | super | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS, Super mode | 2.4 TFLOPS | super | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson Orin NX | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| cpu_model (summary) | Cortex-A78AE | base | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |

### Jetson Orin Nano 8GB

- Product ID: nvidia-jetson-orin-nano-8gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf
- Summary: Entry Ampere SoM; up to 67 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 6-core Cortex-A78AE, 8GB LPDDR5 (102 GB/s), 7–25W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 7–15 W | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Power Envelope, Super mode | 7–25 W | super | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Memory | 8 GB | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 68 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Memory Bandwidth, Super mode (GB/s) | 102 | super | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| CPU Cores | 6 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Tensor Cores | 32 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| NVDLA Engines | 0 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 1,024 | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Module Max Junction Temperature | 105 °C | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Form Factor | 260-pin SO-DIMM (69.6x45mm) | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 40 TOPS | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Max AI Performance, Super mode (TOPS) | 67 TOPS | super | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS, Super mode | 2.1 TFLOPS | super | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson Orin Nano | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| cpu_model (summary) | Cortex-A78AE | base | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |

### Jetson Orin Nano Super Developer Kit

- Product ID: nvidia-jetson-orin-nano-super-developer-kit
- Category: Developer Kit
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf
- Summary: Compact dev kit (67 TOPS Super mode), $249; reference carrier compatible with all Orin NX/Orin Nano modules.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Max Ethernet Speed | 1GbE | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Power Envelope | 7–15 W | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Power Envelope, Super mode | 7–25 W | super | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Memory | 8 GB | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Memory Type | LPDDR5 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 68 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Memory Bandwidth, Super mode (GB/s) | 102 | super | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| CPU Cores | 6 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Tensor Cores | 32 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| NVDLA Engines | 0 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| GPU CUDA Cores | 1,024 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| GPU Architecture | Ampere | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Max Operating Temp (device) | 35 °C | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Min Operating Temp (device) | 0 °C | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Device Type | Developer Kit | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Form Factor | 260-pin SO-DIMM (69.6x45mm) | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 40 TOPS | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Max AI Performance, Super mode (TOPS) | 67 TOPS | super | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Max FP32 TFLOPS, Super mode | 2.1 TFLOPS | super | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| Compute Module Families | Jetson Orin Nano | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| price_usd (summary) | 249 | base | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |

### Jetson T4000

- Product ID: nvidia-jetson-t4000
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_T4000_datasheet.pdf
- Summary: Mid-tier Blackwell Thor SoM; up to 1200 FP4 TFLOPS, 64GB memory, 40–70W — over 4x AGX Orin AI compute with high energy efficiency.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 40–70 W | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Memory | 64 GB | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Memory Type | LPDDR5X | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 273 | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| CPU Cores | 12 | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| GPU CUDA Cores | 1,536 | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| GPU Architecture | Blackwell | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Module Max TTP Temperature | 75 °C | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Module Max Junction Temperature | 115 °C | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 600 TOPS | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Max FP4 AI Performance (TFLOPS) | 1,200 TFLOPS | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 4.7 TFLOPS | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |
| Compute Module Families | Jetson Thor | base | NVIDIA_Jetson_T4000_datasheet.pdf | 1 |

### Jetson TX2

- Product ID: nvidia-jetson-tx2
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: EOL
- Source file: NVIDIA_Jetson_TX2_datasheet.pdf
- Summary: Pascal SoM; 1.33 TFLOPS FP16, 256 CUDA cores, dual-Denver + 4-core Cortex-A57, 8GB LPDDR4, 7.5–15W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 7.5–15 W | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Memory | 8 GB | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Memory Type | LPDDR4 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 59.7 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| CPU Cores | 6 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Tensor Cores | 0 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| NVDLA Engines | 0 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| GPU CUDA Cores | 256 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| GPU Architecture | Pascal | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Module Max TTP Temperature | 80 °C | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Lifecycle Status | EOL | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Form Factor | 400-pin B2B (50x87mm) | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 0.666 TFLOPS | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| Compute Module Families | Jetson TX2 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| cpu_model (summary) | Denver; Cortex-A57 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| fp16_perf (summary) | 1.33 TFLOPS FP16 | base | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |

### Jetson Xavier NX 16GB

- Product ID: nvidia-jetson-xavier-nx-16gb
- Category: System-on-Module
- Manufacturer: NVIDIA
- Platform: Jetson
- Lifecycle: not stated
- Source file: NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf
- Summary: Compact Volta SoM; up to 21 INT8 TOPS, 384 CUDA + 48 Tensor cores, 6-core Carmel, 16GB LPDDR4x, 10–20W.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| Power Envelope | 10–20 W | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Memory | 16 GB | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Memory Type | LPDDR4x | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Memory Bandwidth (GB/s) | 59.7 | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| CPU Cores | 6 | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Tensor Cores | 48 | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| NVDLA Engines | 2 | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| GPU CUDA Cores | 384 | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| GPU Architecture | Volta | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Module Max Junction Temperature | 90 °C | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Device Type | System-on-Module | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Form Factor | 260-pin SO-DIMM (69.6x45mm) | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Max AI Performance (TOPS) | 21 TOPS | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Max FP32 TFLOPS | 0.845 TFLOPS | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Compute Platforms | NVIDIA Jetson | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| Compute Module Families | Jetson Xavier NX | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |
| cpu_model (summary) | Carmel | base | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf | 1 |

### NRU-120S

- Product ID: neousys-nru-120s
- Category: Partner System
- Manufacturer: Neousys
- Platform: Jetson
- Lifecycle: EOL
- Source file: Neousys_NRU_120S_datasheet.pdf
- Summary: Neousys NRU-120S belongs to NRU-120S Series and lists these compliance or environmental test references: CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| PoE | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| mPCIe | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| CAN Bus | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| M.2 Slot | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| M.2 Slots (Key / Size) | M-key 2280 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| SIM Slot | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| USB Ports | 4 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Digital IO | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Serial COM | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| DisplayPort | Yes | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| PCIe Max Generation | 3 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| M.2 Slot Count | 1 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| CAN Port Count | 1 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Ethernet Ports | 4 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| PoE Port Count | 4 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Mini-PCIe Slot Count | 1 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Digital I/O Channels (Total) | 7 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Serial Port Count | 1 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Max Ethernet Speed | 1GbE | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Digital Input Channels | 3 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Digital Output Channels | 4 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| PoE Standard | 802.3at | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Power Input | 8–35 V | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Max Power Consumption | 30 W | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Memory | 32 GB | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Onboard Storage | 32 GB | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| 2.5" Drive Bays | 2 | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Cooling | Fan/Fanless | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Max Operating Temp (device) | 70 °C | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Min Operating Temp (device) | -25 °C | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Operating Temp Condition | Depends on power mode, Depends on installed peripherals | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Manufacturer | Neousys | base | Neousys_NRU_120S_datasheet.pdf | 1 |
| Product Line | NRU-120S Series | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Lifecycle Status | EOL | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| SDK Support | JetPack 4.4 | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Marketplace Listings | NVIDIA Jetson Marketplace | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Partner Programs | NVIDIA Jetson Partner Network | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Certifications | CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Weight | 2,700 g | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Shock Rating | MIL-STD-810G, Method 516.7, Procedure I | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Dimensions | 173 × 230 × 66 mm | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Mounting Type | Wall mount | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Vibration Rating | MIL-STD-810G, Method 514.7, Category 4 | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Max AI Performance (TOPS) | 22 TOPS | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| AI Performance Basis | INT8 TOPS (dense) | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Max FP32 TFLOPS | 1.41 TFLOPS | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| WiFi/Bluetooth | Yes | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Cellular | 4G/LTE | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Compute Modules | Jetson AGX Xavier 32GB | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Compute Platforms | NVIDIA Jetson | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Compute Module Families | Jetson AGX Xavier | base | Neousys_NRU_120S_datasheet.pdf | 2 |
| Humidity Rating | 10%~90%, non-condensing | base | Neousys_NRU_120S_datasheet.pdf | 2 |

### reComputer Industrial J2012

- Product ID: seeed-studio-recomputer-industrial-j2012
- Category: Partner System
- Manufacturer: Seeed Studio
- Platform: Jetson
- Lifecycle: EOL
- Source file: Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf
- Summary: Seeed fanless rugged industrial edge AI computer on Jetson (Xavier NX); 2x RJ45 (PoE opt), RS232/422/485+CAN, IP40, shock 50G, -20~60C, 128GB NVMe, JetPack.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| PoE | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| HDMI | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| mPCIe | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| CAN Bus | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| M.2 Slot | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| M.2 Slots (Key / Size) | B-key, M-key | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| SIM Slot | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| USB Ports | 5 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Digital IO | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Serial COM | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| MIPI Camera Inputs | 2 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| PCIe Max Generation | 4 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| M.2 Slot Count | 2 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| CAN Port Count | 1 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Ethernet Ports | 2 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| PoE Port Count | 1 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Mini-PCIe Slot Count | 1 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Digital I/O Channels (Total) | 8 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Serial Port Count | 1 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Max Ethernet Speed | 1GbE | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Digital Input Channels | 4 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Digital Output Channels | 4 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| PoE Standard | 802.3af | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Power Input | 12–24 V | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Memory | 16 GB | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Onboard Storage | 128 GB | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Cooling | Fanless | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Max Operating Temp (device) | 60 °C | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Min Operating Temp (device) | -20 °C | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Operating Temp Condition | Requires airflow | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Manufacturer | Seeed Studio | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Product Line | Seeed reComputer Industrial | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| Lifecycle Status | EOL | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| SDK Support | JetPack 5.1.3 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Marketplace Listings | NVIDIA Jetson Marketplace | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Partner Programs | NVIDIA Jetson Partner Network | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Certifications | CE, FCC, KC, REACH, RoHS, UKCA | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Weight | 1,570 g | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| IP Rating | IP40 | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Shock Rating | 50G peak acceleration (11 msec) | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Dimensions | 155 × 159 × 57 mm | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Mounting Type | Desktop, DIN rail, Wall mount, VESA | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Vibration Rating | 3 Grms @ 5 ~ 500 Hz, random, 1 hr/axis | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Max AI Performance (TOPS) | 21 TOPS | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Max FP32 TFLOPS | 0.845 TFLOPS | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| WiFi/Bluetooth | Yes | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Cellular | 5G | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Compute Modules | Jetson Xavier NX 16GB | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Compute Platforms | NVIDIA Jetson | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Compute Module Families | Jetson Xavier NX | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| Humidity Rating | 95% @ 40 °C (non-condensing) | base | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |

### EAC-2100

- Product ID: vecow-eac-2100
- Category: Partner System
- Manufacturer: Vecow
- Platform: Jetson
- Lifecycle: Active
- Source file: Vecow_EAC_2100_datasheet.pdf
- Summary: Vecow EAC-2100 fanless edge AI system on Jetson Xavier NX (21 TOPS); 4 GMSL2 Fakra-Z, 4 GigE LAN w/ 2 PoE+, CAN, 9-50V.

| Attribute | Value | Mode | Source file | Page |
|---|---|---|---|---|
| PoE | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| HDMI | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| CAN Bus | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| M.2 Slot | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| M.2 Slots (Key / Size) | B-key 3052, E-key 2230, M-key 2280 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| SIM Slot | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| USB Ports | 6 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| SD/TF Card | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Serial COM | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| DisplayPort | Yes | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| M.2 Slot Count | 3 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| CAN Port Count | 1 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Ethernet Ports | 4 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| PoE Port Count | 2 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Serial Port Count | 2 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| GMSL Camera Inputs | 4 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Max Ethernet Speed | 1GbE | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| PoE Standard | 802.3at | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Power Input | 9–50 V | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Memory | 8 GB | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Onboard Storage | 16 GB | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Cooling | Fanless | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Max Operating Temp (device) | 65 °C | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Min Operating Temp (device) | -20 °C | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Operating Temp Condition | Depends on power mode | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Manufacturer | Vecow | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Product Line | Vecow EAC-2000 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Lifecycle Status | Active | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Marketplace Listings | NVIDIA Jetson Marketplace | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Partner Programs | NVIDIA Jetson Partner Network | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Certifications | CE, FCC, EN50155, EN50121-3-2 | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Weight | 1,300 g | base | Vecow_EAC_2100_datasheet.pdf | 1 |
| Shock Rating | MIL-STD-810G, Method 516.7, Procedure I | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Dimensions | 106.2 × 150 × 62 mm | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Mounting Type | Wall mount, DIN rail | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Vibration Rating | MIL-STD-810G, Method 514.7, Procedure I, Category 4 | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Application Domains | railway | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Max AI Performance (TOPS) | 21 TOPS | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Max FP32 TFLOPS | 0.845 TFLOPS | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Cellular | 5G | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Compute Platforms | NVIDIA Jetson | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Compute Module Families | Jetson Xavier NX | base | Vecow_EAC_2100_datasheet.pdf | 2 |
| Humidity Rating | 5% ~ 95% non-condensing | base | Vecow_EAC_2100_datasheet.pdf | 2 |

## Compatibility (23)

`module_family` rows: the product supports that module family. `module` rows: the exact module the datasheet names. A family match is not an exact module match: read the match note.

| Product | Relation | Compatible with | Catalog modules in same family | Module in catalog | Match note | Source |
|---|---|---|---|---|---|---|
| Blox - MX1010-1 | module_family | Jetson Nano | Jetson Nano | TRUE |  | AI_Blox_Blox_MX1010_1_datasheet.pdf \| p.2 \| table |
| AIB-MN33-S1 | module_family | Jetson Orin NX | Jetson Orin NX 16GB | TRUE | Family match only. The system's memory (8 GB) suggests a different variant than the catalog module(s) | Aetina_AIB_MN33_S1_datasheet.pdf \| p.2 \| table |
| AIB-MN33-S1 | module | Jetson Orin NX 8GB | Jetson Orin NX 16GB | FALSE | Jetson Orin NX 8GB: no datasheet in catalog; the 16GB variant is a different SKU | Aetina_AIB_MN33_S1_datasheet.pdf \| p.2 \| table |
| IGX Orin 700 | module_family | IGX Orin |  | FALSE |  | NVIDIA_IGX_Orin_700_datasheet.pdf \| p.1 \| table |
| IGX T5000 | module_family | IGX Thor | IGX T5000 | TRUE |  | NVIDIA_IGX_T5000_datasheet.pdf \| p.1 \| table |
| IGX Thor Developer Kit Mini | module_family | IGX Thor | IGX T5000 | TRUE |  | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf \| p.1 \| table |
| Jetson AGX Orin 32GB | module_family | Jetson AGX Orin | Jetson AGX Orin 32GB; Jetson AGX Orin 64GB; Jetson AGX Orin Industrial | TRUE |  | NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf \| p.1 \| table |
| Jetson AGX Orin 64GB | module_family | Jetson AGX Orin | Jetson AGX Orin 32GB; Jetson AGX Orin 64GB; Jetson AGX Orin Industrial | TRUE |  | NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf \| p.1 \| table |
| Jetson AGX Orin Industrial | module_family | Jetson AGX Orin | Jetson AGX Orin 32GB; Jetson AGX Orin 64GB; Jetson AGX Orin Industrial | TRUE |  | NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf \| p.1 \| table |
| Jetson AGX Thor T5000 | module_family | Jetson Thor | Jetson AGX Thor T5000; Jetson T4000 | TRUE |  | NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf \| p.1 \| table |
| Jetson AGX Xavier 32GB | module_family | Jetson AGX Xavier | Jetson AGX Xavier 32GB | TRUE |  | NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf \| p.1 \| table |
| Jetson Nano | module_family | Jetson Nano | Jetson Nano | TRUE |  | NVIDIA_Jetson_Nano_datasheet.pdf \| p.1 \| table |
| Jetson Orin NX 16GB | module_family | Jetson Orin NX | Jetson Orin NX 16GB | TRUE |  | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf \| p.1 \| table |
| Jetson Orin Nano 8GB | module_family | Jetson Orin Nano | Jetson Orin Nano 8GB | TRUE |  | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf \| p.1 \| table |
| Jetson Orin Nano Super Developer Kit | module_family | Jetson Orin Nano | Jetson Orin Nano 8GB | TRUE |  | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf \| p.1 \| table |
| Jetson T4000 | module_family | Jetson Thor | Jetson AGX Thor T5000; Jetson T4000 | TRUE |  | NVIDIA_Jetson_T4000_datasheet.pdf \| p.1 \| table |
| Jetson TX2 | module_family | Jetson TX2 | Jetson TX2 | TRUE |  | NVIDIA_Jetson_TX2_datasheet.pdf \| p.1 \| table |
| Jetson Xavier NX 16GB | module_family | Jetson Xavier NX | Jetson Xavier NX 16GB | TRUE |  | NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf \| p.1 \| table |
| NRU-120S | module_family | Jetson AGX Xavier | Jetson AGX Xavier 32GB | TRUE |  | Neousys_NRU_120S_datasheet.pdf \| p.2 \| table |
| NRU-120S | module | Jetson AGX Xavier 32GB | Jetson AGX Xavier 32GB | TRUE | Jetson AGX Xavier 32GB: datasheet in catalog | Neousys_NRU_120S_datasheet.pdf \| p.2 \| table |
| reComputer Industrial J2012 | module_family | Jetson Xavier NX | Jetson Xavier NX 16GB | TRUE |  | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf \| p.2 \| table |
| reComputer Industrial J2012 | module | Jetson Xavier NX 16GB | Jetson Xavier NX 16GB | TRUE | Jetson Xavier NX 16GB: datasheet in catalog | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf \| p.2 \| table |
| EAC-2100 | module_family | Jetson Xavier NX | Jetson Xavier NX 16GB | TRUE | Family match only. The system's memory (8 GB) suggests a different variant than the catalog module(s) | Vecow_EAC_2100_datasheet.pdf \| p.2 \| table |

## QA flags (24)

Automatic checks on the catalog. `warn` = likely datasheet problem or ambiguity to mention to the customer; `info` = context the agent should know.

| Severity | Product | Check | Detail | Source file | Page |
|---|---|---|---|---|---|
| warn | Blox - MX1010-1 | shock_equals_vibration | Shock Rating and Vibration Rating have identical text ('EN 60068-2-6/EN 60068-2-27'); likely a copy error | AI_Blox_Blox_MX1010_1_datasheet.pdf | 1 |
| warn | IGX Orin 700 | no_power_in_table | No Power row in the spec table. Summary says: 'up to 125 W without dGPU'. | NVIDIA_IGX_Orin_700_datasheet.pdf |  |
| warn | IGX Thor Developer Kit Mini | kit_form_factor_is_module | Developer Kit has Form Factor '699-pin B2B (100x87mm)': form factor likely describes the module, not the kit | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf | 1 |
| warn | Jetson Orin Nano Super Developer Kit | kit_form_factor_is_module | Developer Kit has Form Factor '260-pin SO-DIMM (69.6x45mm)': form factor likely describes the module, not the kit | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| warn | reComputer Industrial J2012 | fanless_needs_airflow | Cooling = 'Fanless' but Operating Temp Condition = 'Requires airflow' | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 1 |
| info | AIB-MN33-S1 | family_memory_mismatch | Jetson Orin NX: Family match only. The system's memory (8 GB) suggests a different variant than the catalog module(s) (catalog: Jetson Orin NX 16GB) | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| info | AIB-MN33-S1 | module_not_in_catalog | Jetson Orin NX 8GB: no datasheet in catalog; the 16GB variant is a different SKU | Aetina_AIB_MN33_S1_datasheet.pdf | 2 |
| info | AIB-MN33-S1 | summary_uses_super_mode | Summary '117 TOPS' matches the Super-mode value (ai_perf_tops_super), not the base value | Aetina_AIB_MN33_S1_datasheet.pdf | 1 |
| info | NRU-120S | lifecycle_eol | Lifecycle Status = EOL: warn customers before recommending | Neousys_NRU_120S_datasheet.pdf | 2 |
| info | IGX Orin 700 | family_not_in_catalog | No System-on-Module of family 'IGX Orin' in this catalog | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| info | IGX Orin 700 | summary_only_fact | Summary states '125 W' (power W); the table has no power W value to compare | NVIDIA_IGX_Orin_700_datasheet.pdf | 1 |
| info | IGX T5000 | no_int8_tops | No 'Max AI Performance (TOPS)' row (left blank, not 0); available: fp4_tflops | NVIDIA_IGX_T5000_datasheet.pdf |  |
| info | IGX Thor Developer Kit Mini | no_int8_tops | No 'Max AI Performance (TOPS)' row (left blank, not 0); available: fp4_tflops | NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf |  |
| info | Jetson Nano | no_int8_tops | No 'Max AI Performance (TOPS)' row (left blank, not 0); available: fp32_tflops | NVIDIA_Jetson_Nano_datasheet.pdf |  |
| info | Jetson Orin Nano 8GB | summary_uses_super_mode | Summary '102 GB/s' matches the Super-mode value (memory_bw_gbps_super), not the base value | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| info | Jetson Orin Nano 8GB | summary_uses_super_mode | Summary '67 INT8 TOPS' matches the Super-mode value (ai_perf_tops_super), not the base value | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| info | Jetson Orin Nano 8GB | summary_uses_super_mode | Summary '7–25W' matches the Super-mode value (power_super_max_w), not the base value | NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf | 1 |
| info | Jetson Orin Nano Super Developer Kit | summary_uses_super_mode | Summary '67 TOPS' matches the Super-mode value (ai_perf_tops_super), not the base value | NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf | 1 |
| info | Jetson Orin NX 16GB | summary_uses_super_mode | Summary '10–40W' matches the Super-mode value (power_super_max_w), not the base value | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| info | Jetson Orin NX 16GB | summary_uses_super_mode | Summary '157 INT8 TOPS' matches the Super-mode value (ai_perf_tops_super), not the base value | NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf | 1 |
| info | Jetson TX2 | lifecycle_eol | Lifecycle Status = EOL: warn customers before recommending | NVIDIA_Jetson_TX2_datasheet.pdf | 1 |
| info | Jetson TX2 | no_int8_tops | No 'Max AI Performance (TOPS)' row (left blank, not 0); available: fp32_tflops | NVIDIA_Jetson_TX2_datasheet.pdf |  |
| info | reComputer Industrial J2012 | lifecycle_eol | Lifecycle Status = EOL: warn customers before recommending | Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf | 2 |
| info | EAC-2100 | family_memory_mismatch | Jetson Xavier NX: Family match only. The system's memory (8 GB) suggests a different variant than the catalog module(s) (catalog: Jetson Xavier NX 16GB) | Vecow_EAC_2100_datasheet.pdf | 2 |
