# VCorNLP consumer integration — 2026-12-16

Long Ngo · VCorNLP 0.5.0, Agent Wire ABI v1.0.0

[Consumer SDK and audit](https://github.com/xulytiengviet/vcornlp/tree/83c314005e0d0ca1c060fc8dd30c58678dd6296a)
· [Agent contract](https://github.com/xulytiengviet/vcornlp/blob/83c314005e0d0ca1c060fc8dd30c58678dd6296a/vcornlp/agent_contract.json)
· [Integration manifest](../integrations/vcornlp-agent-abi.json).

The consumer locks CDCABI revision `443f33981627ffd95cd4675f78af923c38a363af`. The wire ABI
fingerprint is `4422069e18a998b3e0523ba2e9fb2b99ccba95262acce4ee351e048de5fd111c`.
The C ABI of this repository is unchanged: legacy 0x0100, interface 0x0200,
capability mask 0x7f, 17 symbol exports. The consumer validates discovery and
uses the authorized native library through an operator configuration.
If not configured, Python or JavaScript reference math is used and reported;
a configured incompatible native library fails closed.

Verified locally: 17/17 native exports; 3/3 original C tests; 829/829
three-backend parity cases; 35/35 consumer tests; fresh wheel MCP smoke.
See the version-pinned consumer audit. The owner-private hosted MCP
exposes nine common tools; local MCP offers four additional optional NLP
tools with authorized local data. No native binaries, licensed data or
third-party converter are redistributed in the consumer MIT SDK.

This consumer freeze is not a change to CDCABI's candidate native freeze
status, independent LTS approvals, physical-device acceptance, registry
rights or licensing. Those gates remain governed by
[LTS signoff](../governance/LTS-SIGNOFF.md) and [third-party rights](../THIRD_PARTY.md).
