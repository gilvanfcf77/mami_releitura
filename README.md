# Releitura de Tax Avoiders

Reinterpretation of the game Tax Avoiders, made with GameMaker Studio. You catch falling money and dodge the taxes before you run out of lives.

**Play it on GX.games:** [Fuja das Taxas](https://gx.games/games/aqf0ee/fuja-das-taxas/tracks/dcb8fe6d-cb0c-4eae-8d3c-ca95fd11ec5c/)

![Fuja das Taxas cover](gxgames/cover_1920x1080.png)

## Technology

- **GameMaker:** the game logic is written in GML, GameMaker's scripting language. The repository has two copies of the project:
  - `gms2/`: the current project, for the current GameMaker (tested on LTS 2026; converted from the original with GameMaker's ProjectTool). Use this one.
  - root folder: the original GameMaker Studio 1.x project, in the `.gmx` format, kept for reference.
- **Objects and events:** each game element is an object that reacts to events:
  - **Step** runs player input, gravity, collision and spawning on every frame.
  - **Collision** applies the effects of money, taxes and hearts.
  - **Draw GUI** shows the coin and life counters, the controls on the home screen and the blinking "press space" prompts.
- **Sound:** retro sound effects (coin, tax, lost money, heart, jump, game over) and a looping chiptune soundtrack, all synthesized by `audio/make_sounds.py` (Python + numpy). Run it to regenerate the `.wav` files, then copy them to `gms2/sounds/`.
- **Global variables:** `global.coins` and `global.lifes` keep the score and lives.
- **Random spawning:** on each step, `obj_controll` has a 2% chance of creating money, a 2% chance of creating a tax and a 0.2% chance of creating a heart, at a random horizontal position.
- **Rooms:** `Start`, `Game` and `Over` are the home, gameplay and game over screens, at 800x600 and 30 steps per second.

## Rules

- You start with 5 lives.
- Catching money adds a coin, and money that reaches the ground costs a life.
- Touching a tax costs a life.
- Catching a heart adds a life.
- The game ends when you have no lives left.

## Controls

| Key | Action |
|---|---|
| Left and right arrows | Move |
| Space | Jump, start the game, or return home from the game over screen |

## Running the game

1. Install GameMaker (the free version is enough).
2. Open `gms2/JogoMami.yyp`.
3. Run the game from the IDE (F5).

The original project (`JogoMami.project.gmx`, in the root folder) opens only in GameMaker Studio 1.x.

## Publishing on GX.games

The game is already registered on GX.games: its ID and team are saved in `gms2/options/operagx/`, so a new upload becomes a new version of the same game.

1. In the IDE, set the target platform to **GX.games** and sign in with the Opera account that owns the game.
2. Click **Create Executable > Upload as Game**.
3. Click **Edit Game on Opera** to review the new version and publish it.

The cover art is in `gxgames/cover_1920x1080.png`. It was generated with a local AI image model, and the title was added with code.
