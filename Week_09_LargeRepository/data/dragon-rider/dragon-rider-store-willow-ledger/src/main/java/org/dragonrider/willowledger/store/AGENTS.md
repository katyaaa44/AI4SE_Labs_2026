# store directory

## Purpose

Production Java source package or directory.

## Important files

- `AuditLedger.java`: Java implementation class `AuditLedger`.
- `CustodyLedger.java`: Java implementation class `CustodyLedger`.
- `TreasuryLedger.java`: Java implementation class `TreasuryLedger`.
- `package-info.java`: Java implementation class `package-info`.

## Important subdirectories

- `dto/`
- `rowmapper/`

## Relevant components and dependencies

- Java package: `org.dragonrider.willowledger.store`.
- Maven module: `dragon-rider-store-willow-ledger`.
- Declared Maven dependencies: `dragon-rider-core`, `spring-jdbc`, `spring-context`, `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `hsqldb`, `spring-test`.

## Documentation metadata

- Agent: Copilot SDK coding assistant
- Model: Copilot SDK runtime model (not exposed in this session)
