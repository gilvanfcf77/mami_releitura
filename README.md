# Releitura de Tax Avoiders

Reinterpretation of the game Tax Avoiders, made with GameMaker Studio. You catch falling money and dodge the taxes before you run out of lives.

## Technology

- **GameMaker Studio 1.x:** the project is stored in the `.gmx` format, and its logic is written in GML, GameMaker's scripting language.
- **Objects and events:** each game element is an object that reacts to events:
  - **Step** runs player input, gravity, collision and spawning on every frame.
  - **Collision** applies the effects of money, taxes and hearts.
  - **Draw GUI** shows the coin and life counters.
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

1. Install GameMaker Studio 1.x. Newer versions of GameMaker may need to import and convert the project.
2. Open `JogoMami.project.gmx`.
3. Run the game from the IDE.
