# Btrfs Auto Balancer (btrfs-auto-balancer)

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-blue?logo=github)](https://github.com/sponsors/kevinveenbirkenbach) [![Patreon](https://img.shields.io/badge/Support-Patreon-orange?logo=patreon)](https://www.patreon.com/c/kevinveenbirkenbach) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20Coffee-Funding-yellow?logo=buymeacoffee)](https://buymeacoffee.com/kevinveenbirkenbach) [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue?logo=paypal)](https://s.veen.world/paypaldonate)

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org)
[![GitHub stars](https://img.shields.io/github/stars/kevinveenbirkenbach/btrfs-auto-balancer.svg?style=social)](https://github.com/kevinveenbirkenbach/btrfs-auto-balancer/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/kevinveenbirkenbach/btrfs-auto-balancer.svg?style=social)](https://github.com/kevinveenbirkenbach/btrfs-auto-balancer/network)

**Btrfs Auto Balancer** is a Python utility that automates the balancing process for Btrfs filesystems. It dynamically adjusts usage thresholds while providing real-time status updates, ensuring efficient storage utilization and improved system performance on your Linux system. ⚙️💾

## 🧭 How it works

```mermaid
flowchart TD
    A["btrfs-auto-balancer TARGET STEP"] --> B{"--drive_path given?"}
    B -- yes --> D["take that mount point"]
    B -- no --> C["findmnt -t btrfs"]
    C --> C2{"any btrfs mount found?"}
    C2 -- no --> X["No Btrfs filesystems found - exit 1"]
    C2 -- yes --> D
    D --> E["N = 0"]
    E --> F["btrfs balance start -dusage=N -musage=N"]
    F --> G{"balance process still running?"}
    G -- yes --> H["btrfs fi df + btrfs balance status, wait 2s"]
    H --> G
    G -- no --> I{"N equals TARGET?"}
    I -- yes --> Z["next mount, or exit 0"]
    I -- no --> J["N = N + STEP, at most TARGET"]
    J --> F
```

`btrfs-auto-balancer 20 5` therefore runs five passes, at `-dusage=0`, `5`, `10`, `15` and `20`. A threshold selects every chunk that is filled to less than it, and `0` selects the empty ones, so the first pass frees the empty chunks without copying anything, and each later pass has that space to rewrite the next fuller chunks into.

## 🎯 Purpose

Btrfs Auto Balancer simplifies Btrfs volume maintenance by automating the balance process. It dynamically raises usage thresholds (for both data and metadata) and displays real-time status updates during balancing operations. Whether you're managing a single drive or all mounted Btrfs filesystems, this tool helps keep your system optimized.

## 🚀 Features

- **Dynamic Balancing:** Automatically raises disk usage thresholds during balancing operations. 🔄
- **Real-Time Monitoring:** Continuously displays current Btrfs filesystem status and balance progress. 📊
- **Multi-Drive Support:** Balances a specific drive if provided, or processes all mounted Btrfs volumes if no drive is specified. 💻
- **Flexible Parameters:** Easily adjust the target threshold and the step to suit your system's needs. 🔧

## 🛠 Requirements

- **Python 3.10+** 🐍
- **Linux Operating System** 🐧
- **`findmnt`** on `PATH` — discovers the mounted Btrfs filesystems (`util-linux`)
- **`btrfs`** on `PATH` — runs the balance and reports its status (`btrfs-progs`)
- **root privileges** for the balance itself

If a required command is missing, the tool exits with code `127` and a one‑line error instead of a traceback.

## 📥 Installation

```bash
pip install btrfs-auto-balancer
```

pip is the single supported installation path.

The package installs **two** identical commands: `btrfs-auto-balancer` (primary) and `btrfsauba` (kept for older documentation and scripts).

## 🚀 Usage

### Balancing a Specific Btrfs Drive

```bash
sudo btrfs-auto-balancer <target_usage> <usage_step> --drive_path <drive_path>
```

### Balancing All Mounted Btrfs Drives

```bash
sudo btrfs-auto-balancer <target_usage> <usage_step>
```

Replace `<target_usage>` with the usage threshold of the last pass (for both data and metadata), from `1` to `100`, and `<usage_step>` with the amount the threshold rises after each pass. The step must be **greater than zero**, because a step of `0` would loop forever.

Balancing starts at `0` and ends with the target, also when the step does not fit evenly: `btrfs-auto-balancer 20 15` runs at `-dusage=0`, `15` and `20`.

### Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Finished. |
| `1` | No Btrfs filesystem was found, or a pass failed. The later passes of that filesystem are left out, the other filesystems are still balanced. |
| `2` | Invalid command line arguments, including a target outside `1` to `100` or a step of zero or less. |
| `127` | A required command is not installed. |

## 🧪 Development

```bash
make lint              # ruff check + ruff format --check
make format            # apply ruff format
make test              # unit + integration tests
make test-unit
make test-integration
make test-e2e          # install the package in a container and exercise the CLI
```

Tests run against the working tree — the `Makefile` puts `src/` on `PYTHONPATH`, so no install is needed. The integration tests stub `findmnt` on `PATH`, so no real filesystem is ever touched.

## 📜 License

This project is licensed under the GNU Affero General Public License v3.0. See the [LICENSE](./LICENSE) file for details.

## 👨‍💻 Author

Developed by **Kevin Veen-Birkenbach**

- Email: [kevin@veen.world](mailto:kevin@veen.world)
- Website: [https://www.veen.world/](https://www.veen.world/)

---

Happy balancing! ⚖️💡
