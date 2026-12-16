<picture>
  <source media="(max-width: 760px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/hieuvoq/hieuvoq/refs/heads/codex/profile-assets/profile-dark-mobile.svg">
  <source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/hieuvoq/hieuvoq/refs/heads/codex/profile-assets/profile-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/hieuvoq/hieuvoq/refs/heads/codex/profile-assets/profile-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/hieuvoq/hieuvoq/refs/heads/codex/profile-assets/profile-light.svg" alt="Hieu Vo · Backend Blockchain. I build DEX routing, swap simulation, pricing and indexing services for EVM and Sui using Go, Node.js and TypeScript. Public contributions for @hieuvoq and @hieuvq98 are shown separately.">
</picture>

<p align="center">
  <a href="https://github.com/hieuvoq/evm-log-diff">evm&#8209;log&#8209;diff</a> ·
  <a href="https://github.com/hieuvoq/erc20-check">erc20&#8209;check</a> ·
  <a href="https://github.com/hieuvoq/chain-event-indexer">chain&#8209;event&#8209;indexer</a> ·
  <a href="https://github.com/hieuvoq/rpc-watch-bot">rpc&#8209;watch&#8209;bot</a>
</p>

<details>
<summary><strong>Project demos &amp; mainnet reports</strong></summary>

### Alice paid Bob. Why does the indexer say Bob paid Alice?

A contract upgrade moved `indexed` from the payer to the recipient. Both ABIs decoded the same 100-unit payment without an error. The old ABI reversed the addresses.

[![The old ABI shows Bob paying Alice. The new ABI shows Alice paying Bob.](assets/alice-bob.gif)](https://github.com/hieuvoq/evm-log-diff#try-it-with-alice-and-bob)

[Run the Alice/Bob demo offline](https://github.com/hieuvoq/evm-log-diff#try-it-with-alice-and-bob)

- **Token checks** · On two mainnet forks, a wallet could transfer Digital Minimalism, but selling half or all of its balance reverted. USDC trades succeeded on both forks. [Read the CRITICAL report](https://github.com/hieuvoq/erc20-check#mainnet-example-why-digital-minimalism-received-critical) or [inspect FLOKI’s transfer taxes](https://github.com/hieuvoq/erc20-check#mainnet-example-why-floki-received-notice).
- **Event indexing** · Replaying 191 events inserted zero new rows. All 669 IDs in PostgreSQL matched an independent RPC read. [Reproduce the Sepolia recovery test](https://github.com/hieuvoq/chain-event-indexer#recovery-demo).
- **RPC monitoring** · Two RPCs can agree and still be stale. The bot alerts when both stop advancing and again when they recover. [Try the bot locally](https://github.com/hieuvoq/rpc-watch-bot#try-it-locally).

</details>

<details>
<summary><strong>GitHub Wrapped · Work account @hieuvq98</strong></summary>

[![GitHub Wrapped for my work account @hieuvq98](https://git-wrapped.com/api/github/wrapped-card?username=hieuvq98&theme=0)](https://git-wrapped.com/profiles/hieuvq98)

[Work profile](https://github.com/hieuvq98) · [Git Wrapped](https://git-wrapped.com/profiles/hieuvq98)

</details>
