### Changed
- New install requirement `interaktiv.framework>=15.8.0`. [@redram404](https://github.com/redram404)
### Fixed
- `GET @prompts` reads `page` and `size` as validated ints: missing, empty, non numeric, repeated or out of range values fall back to page 1 and size 100, size is capped at 100. Before, both were forwarded as lists of strings to the Kyra backend. [@redram404](https://github.com/redram404)
