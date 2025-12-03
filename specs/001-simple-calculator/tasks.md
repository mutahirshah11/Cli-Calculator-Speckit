# Tasks: Simple Calculator

**Spec**: `specs/001-simple-calculator/spec.md`
**Plan**: `specs/001-simple-calculator/plan.md`
**Status**: Complete

## Phase 1: Setup
*Goal: Initialize project structure and environment.*

- [x] T001 Create project directory structure (`src/`, `tests/unit/`)
- [x] T002 Create empty `src/__init__.py` and `tests/__init__.py`

## Phase 2: Foundational
*Goal: Establish core internal structures.*

- [x] T003 Create `src/engine.py` with initial `Token` class and types

## Phase 3: User Story 1 - Basic Arithmetic (P1)
*Goal: Implement core arithmetic (+, -, *, /) for integers.*
*Independent Test: `python -m unittest tests/unit/test_engine.py` should pass arithmetic tests.*

- [x] T004 [US1] Create `tests/unit/test_engine.py` with tests for Tokenizer (integers, operators)
- [x] T005 [US1] Implement `tokenize` function in `src/engine.py` handling integers and `+ - * /`
- [x] T006 [US1] Add tests for `evaluate` function to `tests/unit/test_engine.py` (precedence, basic ops)
- [x] T007 [US1] Implement `evaluate` function in `src/engine.py` (parser/evaluator logic)
- [x] T008 [US1] Create `tests/unit/test_cli.py` testing CLI argument parsing and stdout
- [x] T009 [US1] Implement `src/cli.py` to parse args, call engine, and print result

## Phase 4: User Story 2 - Decimal Support (P2)
*Goal: Enable floating point calculations.*
*Independent Test: Verify `2.5 + 2.5 = 5.0`.*

- [x] T010 [US2] Add decimal tokenization and evaluation tests to `tests/unit/test_engine.py`
- [x] T011 [US2] Update `src/engine.py` tokenizer and evaluator to support float values

## Phase 5: User Story 3 - Error Handling (P2)
*Goal: Graceful failure modes for invalid input and math errors.*
*Independent Test: Verify `1/0` prints error to stderr.*

- [x] T012 [US3] Add test cases for DivisionByZero and InvalidCharacter to `tests/unit/test_engine.py`
- [x] T013 [US3] Update `src/engine.py` to raise specific exceptions for errors
- [x] T014 [US3] Add CLI error output tests (stderr check, exit code 1) to `tests/unit/test_cli.py`
- [x] T015 [US3] Update `src/cli.py` to catch engine exceptions and print formatted "Error: ..." to stderr

## Final Phase: Polish & Verification
*Goal: Ensure quality and adherence to constraints.*

- [x] T016 Run all unit tests `python -m unittest discover tests` and ensure 100% pass

## Dependencies
1. **Setup** (T001-T002) -> **Foundational** (T003)
2. **Foundational** -> **US1** (T004-T009)
3. **US1** -> **US2** (T010-T011)
4. **US1** -> **US3** (T012-T015) (US2 and US3 can be done in parallel after US1)

## Parallel Execution Opportunities
- T004/T005 (Engine Core) and T008/T009 (CLI Shell) can be developed independently if specific interface is agreed upon early, but T009 requires T005/T007 to actually calculate.
- T010 (US2) and T012 (US3) are independent extensions of the engine.