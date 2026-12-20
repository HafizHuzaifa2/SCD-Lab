# SCD / modular architecture

## Layers
- **App composition:** `src/app` connects feature modules and shared layout.
- **Feature UI:** each `src/features/<feature>/components` contains focused React components.
- **Services:** each feature's `services` folder owns external requests or feature operations.
- **Hooks:** reusable stateful browser behaviour (for example, geolocation) lives in the owning feature.
- **Shared:** reusable buttons, icons/layout helpers, constants and local-storage utilities.

## Principles applied
- **Single responsibility:** map rendering, search form, place categories, route planning and reports are separate components.
- **Separation of concerns:** components render UI; services perform HTTP requests; repositories persist browser data.
- **Encapsulation:** feature internals are imported through their component/service boundaries.
- **DRY:** shared storage and status components avoid repeated logic.
- **Dependency direction:** feature UI calls its own service/repository; shared utilities do not depend on feature modules.

## Module tree
`map`, `search`, `places`, `navigation`, `traffic`, `routines`, `location`, `devices`, `saved`, and `history`.
