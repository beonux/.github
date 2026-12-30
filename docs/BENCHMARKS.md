# Beonux · verification notes

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| USB boot to a usable desktop | 60-second target, unmeasured | Record hardware, firmware and USB model |

Run `make check` twice and inspect `git diff`. A second build should leave the same output. For the USB target, use the procedure of [beonux-core](https://github.com/beonux/beonux-core/blob/main/docs/BENCHMARKS.md).

Record the commit with `git rev-parse HEAD`, the environment and the complete output. A successful source check cannot establish desktop speed, hardware compatibility or recovery after a power loss.
