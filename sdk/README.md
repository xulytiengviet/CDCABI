Rust and Go are source bindings for dot only, not full SDK parity. Build static library in build/ first; CDC_LIB_DIR=$PWD/build cargo test --manifest-path sdk/rust/Cargo.toml; (cd sdk/go && go test ./...). No registry publication. Native .NET package Windows x64 only. All wrappers use the canonical C core for dot.

RC2 extends .NET, Rust and Go to Base27, CRT, pack/unpack, dot/packed dot, matvec, tensor layout, and version/capabilities. Full distribution matrix, language oracle and independent review remain open; no registry publication.
