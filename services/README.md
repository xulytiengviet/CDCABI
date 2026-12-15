Local REST: python -m services.rest. POST /dot with {"x":[2,-3],"w":[1,-1]}. No remote exposure, authentication, or TLS; do not expose port externally. MCP: install optional mcp SDK and run python -m services.mcp_server over stdio. Only dot/version; no filesystem or arbitrary executable tools. No production service SLA.

CI smoke dependency constraints are in requirements-smoke.txt. They are compatibility constraints, not a production security attestation; review/update dependencies before LTS.
