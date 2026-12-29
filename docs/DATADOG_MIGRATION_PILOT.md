# Draft: Design grammar-backed Sublime syntax and diagnostics

Retain working syntax definitions until a tested adapter exists. Reuse canonical grammar test fixtures for highlighting scope mapping, comments, strings, ownership operators and actor keywords. Do not assume Sublime supports Tree-sitter directly: generate/validate its native syntax definition or integrate through supported plugin interfaces. Optional diagnostics use shared native tool protocol, with UTF offset conversion and document version checks. Test syntax-only offline operation and missing tool gracefully. Compare golden scopes, malformed-source recovery and editor startup without requiring a JVM.

## Dependencies and gates
See [syntax agreement](https://github.com/atto-lang/atto-spec/pull/522), [native analyzer](https://github.com/atto-lang/atto-static-analysis.rs/pull/13), [benchmark protocol](https://github.com/atto-lang/atto-benchmarks/pull/16) and [incremental index](https://github.com/atto-lang/atto-index.rs/pull/132). Reconcile existing work before implementation. No implemented feature or executed-test claim.
