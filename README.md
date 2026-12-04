# <img src='icon.svg' card_color='#22a7f0' width='50' height='50' style='vertical-align:bottom'/> Guess the number

Say “guess the number”: Emkay thinks of a number from one to ten and says higher or lower. Five guesses – a loop that waits for an answer each time.

## Say

- “let's play guess the number”

## Made with Emkay Blocks

This skill was made with [Emkay Blocks](https://blocks.emkay.ai): the blocks
are in `blocks.json` – open that file in Emkay Blocks to change them. The
skill itself is a normal OpenVoiceOS skill (`ovos_skill_guess_the_number_example/`), so it runs on any
OpenVoiceOS, not only on [Emkay](https://emkay.ai).

Want to go further? Open it in [Emkay Code](https://dev.emkay.ai/code) and change
the Python – then the blocks no longer match, and that's fine.

## Make it yours

- **The icon** – `icon.svg`, in a blue dashed "make it yours" frame, is a
  stand-in – choose one under *About the skill* in Emkay Blocks, or put your own drawing there (512 × 512, SVG or PNG; a PNG is then
  `icon.png`, so change the name here and in `skill.json`). The store shows it.
- **This text** – change `README.md`, or write it in Emkay Blocks under
  *About the skill*. Tell people what the skill does and what to say.
- **Name, description and examples in the store** – `ovos_skill_guess_the_number_example/locale/<language>/skill.json`,
  or *About the skill* in Emkay Blocks, in every language the skill speaks.

Want it to look like emkay-voice's own skills? [emkay-voice/design](https://github.com/emkay-voice/design) shows how.

Install: `pip install git+https://github.com/emkay-voice/ovos-skill-guess-the-number-example`

One of Emkay Blocks' examples – [open it as blocks](https://blocks.emkay.ai/?example=guess), or start your own from it in
Emkay Code (*Emkay: New skill…*). This repository is made from the example by Emkay Blocks' CI
([emkay-voice/blocks](https://github.com/emkay-voice/blocks/blob/main/examples/guess.json)): change it there.

## License

Apache-2.0 (in `pyproject.toml`) – yours to change.
