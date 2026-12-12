# store directory

## Purpose

Production Java source package or directory.

## Important files

- `AbstractRelicVault.java`: Java implementation class `AbstractRelicVault`.
- `InMemoryRelicVault.java`: Java implementation class `InMemoryRelicVault`.
- `JdbcEventMapper.java`: Java implementation class `JdbcEventMapper`.
- `JdbcFeatureMapper.java`: Java implementation class `JdbcFeatureMapper`.
- `JdbcQueryBuilder.java`: Java implementation class `JdbcQueryBuilder`.
- `JdbcStoreConstants.java`: Java implementation class `JdbcStoreConstants`.
- `RelicLedger.java`: Java implementation class `RelicLedger`.
- `package-info.java`: Java implementation class `package-info`.

## Important subdirectories

- `kv/`

## Relevant components and dependencies

- Java package: `org.dragonrider.store`.
- Maven module: `dragon-rider-core`.
- Declared Maven dependencies: `junit`, `hsqldb`, `commons-dbcp`, `mockito-all`, `spring-jdbc`, `jackson-databind`.

## Documentation metadata

- Agent: Copilot SDK coding assistant
- Model: Copilot SDK runtime model (not exposed in this session)
