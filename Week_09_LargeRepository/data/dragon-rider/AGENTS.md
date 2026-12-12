# dragon-rider directory

## Purpose

Maven parent and aggregation module for the Dragon Rider feature-toggle project.

## Important files

- `pom.xml`: Aggregates the Maven modules and manages project-wide dependencies and build plugins.
- `.java-version`: Specifies the Java version used for repository development.

## Important subdirectories

- `dragon-rider-core/`: Core feature-toggle implementation.
- `dragon-rider-rune-ward/`, `dragon-rider-herald-hall/`, `dragon-rider-citadel-watch/`, `dragon-rider-test/`: Supporting core, integration, and test modules.
- `dragon-rider-web/`, `dragon-rider-webapi/`, `dragon-rider-webapi-gryphon-codex/`: Web and API modules.
- `dragon-rider-store-*`: Persistence and storage integrations.
- `dragon-rider-utils-json/`, `dragon-rider-security-spring/`, `dragon-rider-strategy-oracle-brew/`: Utility, security, and strategy modules.

## Relevant components and dependencies

- Maven parent coordinates Java 8 compilation and modules listed in `pom.xml`.
- The project includes Spring, JUnit, Mockito, SLF4J/Logback, database, web, and JSON dependencies.

## Documentation metadata

- Agent: AI assistant using Copilot SDK in VS Code
- Model: Copilot SDK runtime model
