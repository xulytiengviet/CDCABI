# Physical ESP32-S3 test protocol
Build component firmware, flash owned hardware, capture full serial boot and CDC_MEASURE JSON. Record board SKU, CPU clock, PSRAM, SDK version, firmware SHA256, temperature and serial capture hash. Repeat 10 independent boots; report median/p95 latency and min free heap. Measure voltage/current with external calibrated meter at supply, subtract idle baseline using same interval; report joules and uncertainty. Do not estimate energy from elapsed time alone. Run golden vector on device, record dot and compare host. No physical gate awarded by cross-build. Keep original logs and meter exports for independent review.

## Evidence collector
Download firmware from target conformance artifact for the exact commit. Save ten raw UART logs named boot-01.log through boot-10.log. Prepare metadata JSON with board, cpu_mhz, psram_bytes, idf_version, temperature_c, meter, calibration_reference, measurement_uncertainty_j and 40-hex commit. Export raw calibrated meter samples CSV columns boot,phase,time_s,voltage_v,current_a (boot=boot-01 etc; active/idle). Synchronize active interval with firmware timing, use at least ten samples per phase; if instrument is too slow, use a faster meter or longer separately reviewed firmware workload. Run:

    python tools/esp_evidence.py --firmware cdcabi_esp32.bin --logs logs --power power.csv --metadata metadata.json --output esp-report.json

Collector integrates trapezoidal energy, adjusts idle power by active duration, records hashes and reports median/p95 latency and minimum heap. Below-uncertainty energy is flagged, not treated as measured savings. Raw logs, calibration and exact firmware must be reviewed by a human; JSON alone never grants esp_hardware points.
