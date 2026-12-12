# resources directory

## Purpose

Test configuration and resource directory.

## Important files

- `applicationContext-jdbc-test.xml`: XML configuration or resource `applicationContext-jdbc-test.xml`.
- `ddl-prefix-data.sql`: SQL schema, data, or migration resource `ddl-prefix-data.sql`.
- `ddl-prefix-schema.sql`: SQL schema, data, or migration resource `ddl-prefix-schema.sql`.
- `ff-store.sql`: SQL schema, data, or migration resource `ff-store.sql`.
- `schemanamed-ff-store.sql`: SQL schema, data, or migration resource `schemanamed-ff-store.sql`.

## Important subdirectories

- No directly contained subdirectories.

## Relevant components and dependencies

- Maven module: `dragon-rider-store-willow-ledger`.
- Declared Maven dependencies: `dragon-rider-core`, `spring-jdbc`, `spring-context`, `dragon-rider-test`, `junit`, `jcl-over-slf4j`, `logback-classic`, `hsqldb`, `spring-test`.

## Documentation metadata

- Agent: Copilot SDK coding assistant
- Model: Copilot SDK runtime model (not exposed in this session)
