---
type: idea
words: 1509
sources: 20
source: "https://en.wikipedia.org/w/index.php?oldid=1383167007"
licence: CC BY-SA 4.0
trust: community, cited
checked: 2026-11-01
made: build.py
aliases:
  - "Move generation"
---

# Move generation

**Move generation** is the computational process by which a program identifies the legal moves available from a given game state in [[Computer chess|computer chess]] and generally other strategy games. In [[General game playing|general game playing]], the engine must produce only valid moves before evaluation can begin. Pseudo-legal moves follow basic movement rules, and fully legal moves satisfy all higher-level constraints such as check (chess). Because the number of possible positions grow exponentially with [[Ply (game theory)|search depth]], move generation has a major effect on speed and search.

The field developed alongside early chess programming in the 1950s and later progressed through new board representations, data structures and hardware support. Early systems depended on simple array-based boards and strict square-by-square testing, while later programs used methods such as the mailbox board, [[Bitboard|rotated bitboards]] and [[Bitboard|magic bitboards]]. Some engines also used move generation using custom chips, like Belle and Deep Blue.

## Definition

In the context of computer chess and in general strategic games, move generation refers to the specific computational process where an algorithm identifies every legal transition from a given state. This fundamental component of a [[General game playing|general game playing engine]] must follow the defined rules of the game to ensure the search algorithm only evaluates valid positions. Developers often distinguish between pseudo-legal moves, which follow basic piece movement patterns, and strictly legal moves that also include complex restrictions like check (chess).

The total number of potential outcomes grow exponentially as the [[Ply (game theory)|search depth]] increases. [[Bitboard]]s represent the game state through 64-bit integers. Bitboards use bitwise operations to calculate piece movements efficiently. Pseudo-legal generation speeds up the calculation process further by temporarily ignoring whether a move accidentally leaves the king in check. Advanced systems integrate precomputed attack tables for "sliding pieces" like rooks and queens to eliminate redundant real-time processing.

## History

Move generation developed during the 1950s alongside the foundational concepts of Alan Turing and Claude Shannon. Early programs ran on massive mainframe computers and relied on piece-centric array systems to determine valid board moves, because physical computer memory was limited, engineers had to write highly restrictive instructions that checked every square on the board sequentially.

During the 1970s, researchers at Northwestern University created the Chess series of programs, which introduced advanced board representations to reduce redundant processing loops. The introduction of the mailbox board design provided quick out-of-bounds error handling; at the same time, university labs started experimenting with custom microchips engineered to execute move generation tasks directly in hardware.

The Belle chess engine demonstrated that offloading the move generation loop to custom circuitry could increase the number of nodes evaluated per second, and this hardware approach led to Deep Blue.

Calculating sliding attacks for rooks and bishops remained a problem because other pieces blocked them, requiring programs to track board occupancy, so software engineers resolved this issue by using [[Bitboard|rotated bitboards]]. However, rotated bitboards still needed additional processing time to keep the various board views synchronized after every single move. To overcome the computational overhead of rotated bitboards, developers invented [[Bitboard|magic bitboards]] to handle sliding piece generation using [[Zobrist hashing|hashing]]. The engine only verifies the legality of a move if the search algorithm decides to explore that specific branch, which saves valuable computing cycles on paths that are pruned.

## Core concepts

Move generation depends on memory architecture, state tracking, and algorithmic verification to populate the game tree. The data structure chosen for move representation must pack original squares, target squares, and special flags into compact bit fields to conserve system memory. The generator then processes these structures through either pseudo-legal or strict legal move filters. Pseudo-legal generation speeds up the initial phase by delaying king safety checks while legal generation immediately validates all spatial and tactical constraints before passing data to the search loop.

### Legal moves and pseudo-legal moves

In abstract strategy game programming, a pseudo-legal move represents any action that follows basic piece mechanics but ignores broader constraints like immediate loss conditions. The engine checks whether the move follows to movement rules of the game. but this calculation does not check if the move violates the rules of its corresponding game. Generating these moves requires very little computation because the system skips complex safety verification steps.

A legal move must satisfy every rule of the game and also preserve all mandatory safety requirements in the game states. Engines filter out illegal moves by simulating the action and analyzing the next board position. If the simulated state reveals that the player or the engine has violated a core rule or allowed an instant defeat in the game, the engine rejects the move.

### Move representation

In [[Game theory|game theory]] and computer game playing, a move representation defines the internal data structure used to encode a player's legal action within a specific board state. This architectural choice directly determines the computational efficiency of the broader move generation subsystem across various strategic games like chess, shogi, and Go. Developers often pack critical execution data into a single 16-bit or 32-bit integer by using bitmask operators to save cache memory and minimize overhead. This compressed format typically holds the starting coordinate, the arrival coordinate, the moving piece type, and the distinct flag bits for special moves in chess like castling, en passant, or piece promotion.

### Board representation

Board representation is the internal model a game engine uses to store the current position, and for board games it can be built in several ways. The bitboard method represents a board game by encoding various information about the position. Move generation reads that encoded position to determine the legal continuations, so the representation has to make occupied squares, piece types, and other such rule data available to query.

The choice of move generator applies to how it works during search. Specifically, the move generation is used many times, meaning an efficient generator is needed to maintain performance. This efficiency can be achieved by storing all possible moves in precomputed data so the program can access them quickly. For non-sliding pieces, this lets the program filter destination squares directly from cached move sets, while sliding pieces need extra data tied to rank, file, or diagonal occupancy because their legal moves depend on the current line on the board.

## Generation methods

Move generation methods define the specific instructions and computer code used to calculate all valid actions a general game playing engine can execute from a specific state. Within these generation methods, move generation works as the core component that fills the search tree, directly determining the speed and accuracy of the next evaluation phase. Programs apply rule-based generation to enforce complex game constraints sequentially, ensuring total legality at the cost of processing speed.

Piece-based generation scans only the active pieces on the board to find potential actions. General game playing engines simplify this process by using table-driven and lookup-based methods, which pull precalculated moves from memory to bypass real-time computation.

Bitboards, and other similar variants like PEXT Bitboard, rotated bitboards, use parallel bitwise operations on binary arrays to find valid moves instantly. Incremental and cached generation methods reuse calculations from previous turns, updating only the specific parts of the board that changed.

### Rule-based move generation

Rule-based move generation uses explicit code to apply the rules of a game to a specific state. A specialized function basically implements all of the rules to strictly verify which actions are valid. This process generates a list of all the legal moves as output, ensuring the software knows all rules before it begins any strategic search. Incremental generation will usually work faster than listing every option immediately, allowing the engine to process strictly necessary branches first.

### Piece-based move generation

Piece-based move generation is an algorithmic approach in computer chess that scans the board to locate individual pieces and calculates their legal destinations one by one. In move generation, this strategy isolates each active piece on the chessboard to determine its valid moves.

The engine uses specialized data structures like mailbox arrays or bitboards to identify piece coordinates sequentially. For each piece found, the system applies sliding piece or stepper piece rules to find empty squares or enemy captures.

### Table-driven and lookup-based generation

Table-driven and lookup-based methods store precalculated actions in computer memory to bypass real-time computing during game tree search. Move generation functions inside search algorithms by retrieving precomputed data and for non-sliding pieces, move generation queries cached move sets to filter destination squares directly from memory.

For sliding pieces, the generator accesses precomputed attack tables combined with line occupancy states to cut redundant calculation along ranks, files, and diagonals.

### Other optimized representations

Other optimized representations are data structures designed to reduce computational complexity and memory usage during state evaluation. These methods store spatial states inside compact arrays or single bit masks.

The 0x88 board representation uses a 128-element array where rank and file indices occupy separate 4-bit nibbles. Modern programs use magic bitboards and PEXT instruction tables, which use perfect hashing to map piece locations to pre-computed move bitmasks in memory.

## See also

- [[Bitboard]]
- [[Evaluation function]]
- [[Zobrist hashing]]
- [[Move ordering]]

## Games linked to this

```base
filters:
  and:
    - note.type == "game"
    - file.hasLink(this.file)
views:
  - type: table
    name: Games
    limit: 200
    order:
      - file.name
      - note.year
      - note.genre
      - note.developer
      - note.words
    sort:
      - property: note.words
        direction: DESC
```

## Where the facts come from

- A GA based method for search-space reduction of chess game-tree: <https://link.springer.com/article/10.1007/s10489-017-0918-z>
- A Review of Game-Tree Pruning: <https://journals.sagepub.com/doi/abs/10.3233/ICG-1986-9102>
- Bitboard Methods for Games: <https://journals.sagepub.com/doi/abs/10.3233/ICG-2014-37202>
- Piece by Piece: Building a Strong Chess Engine, Vrije Universiteit Amsterdam: <https://www.cs.vu.nl/~wanf/theses/vrzina-bscthesis.pdf>
- Programming a Computer for Playing Chess, Taylor & Francis: <https://vision.unipv.it/IA1/ProgrammingaComputerforPlayingChess.pdf>
- A Chess Playing Program for the IBM 704, Association for Computing Machinery: <https://dl.acm.org/doi/pdf/10.1145/1457769.1457813>
- Rotated Bitmaps, a New Twist on an Old Idea: <https://journals.sagepub.com/doi/10.3233/ICG-1999-22403>
- Parallel Chess Searching and Bitboards: <https://www.cs.cmu.edu/afs/cs/academic/class/15418-s12/www/competition/www.contrib.andrew.cmu.edu/~jvirdo/rasmussen-2004.pdf>
- How Computers Play Chess, Computer Science Press: <https://archive.org/details/howcomputersplay0000levy>
- Bitmap Move Generation in Chess: <https://journals.sagepub.com/doi/10.3233/ICG-1984-7304>
- Chess Engine Techniques Analysis: <https://is.muni.cz/th/sz5ji/bachelor_thesis_ondrej_franko_text.pdf>
- Encyclopedia of Machine Learning, Springer Science+Business Media: <https://link.springer.com/referencework/10.1007/978-0-387-30164-8>

---
Text from Wikipedia, "Move generation", by its authors, [this version](https://en.wikipedia.org/w/index.php?oldid=1383167007), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changed: made into a note, pictures, tables and reference marks left out.
