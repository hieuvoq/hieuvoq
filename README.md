# Hi, I'm Hieu

I build Go tools for Ethereum event indexing, token behavior analysis, and RPC monitoring. One question connects these projects: when an API reports what happened on-chain, what evidence can a developer check?

## One log, two different payments

Alice pays Bob 100 units. An upgrade moves `indexed` from the payer to the recipient. Both ABIs still decode the same log, but the old ABI says Bob paid Alice. I built **evm-log-diff** to show which fields an indexer would write differently.

![Animated evm-log-diff output. The old ABI reads Bob as the payer and Alice as the recipient. The new ABI reads Alice as the payer and Bob as the recipient. Both read 100 units.](assets/alice-bob.gif)

The animation labels the fixture addresses as Alice and Bob for readability. [Run the demo with the full addresses](https://github.com/hieuvoq/evm-log-diff#try-it-with-alice-and-bob).

## Two more projects

- **erc20-check** measures what a wallet actually receives when trading an ERC-20. On two Ethereum forks, a wallet could transfer the token to another wallet, yet selling half or all of its balance reverted. A USDC control trade succeeded on both forks. [Read the mainnet investigation](https://github.com/hieuvoq/erc20-check#mainnet-example-why-digital-minimalism-received-critical).
- **chain-event-indexer** stores EVM events in PostgreSQL and serves them over HTTP. Its recovery demo shows how the indexer catches up after a restart without counting the same event twice. [See the recovery demo](https://github.com/hieuvoq/chain-event-indexer#recovery-demo).
