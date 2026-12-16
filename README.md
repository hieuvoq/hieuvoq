![Hieu Vo · Backend Blockchain · Go, Ethereum and PostgreSQL. Logs flow through an indexer into a database.](assets/backend-blockchain.svg)

I’m Hieu. I build Go tools to check what Ethereum indexers record, what tokens let traders do, and when RPC nodes fall behind.

## Alice paid Bob. Why does the indexer say Bob paid Alice?

A contract upgrade moved `indexed` from the payer to the recipient. The event signature stayed the same. Both ABIs decoded the payment of **100 units** without an error, but the old ABI swapped the two addresses.

[![evm-log-diff decodes one log twice. The old ABI shows Bob paying Alice. The new ABI shows Alice paying Bob.](assets/alice-bob.gif)](https://github.com/hieuvoq/evm-log-diff#try-it-with-alice-and-bob)

[**Run the Alice/Bob demo**](https://github.com/hieuvoq/evm-log-diff#try-it-with-alice-and-bob) · [Explore evm-log-diff](https://github.com/hieuvoq/evm-log-diff) · Works offline

## More experiments

### [erc20-check](https://github.com/hieuvoq/erc20-check) · Can a wallet sell what it can transfer?

On two Ethereum mainnet forks, a wallet could transfer Digital Minimalism to another wallet. Selling **50% or 100%** reverted on both forks. The USDC control trade succeeded each time.

[Read the CRITICAL report](https://github.com/hieuvoq/erc20-check#mainnet-example-why-digital-minimalism-received-critical) · [See how FLOKI taxes were measured](https://github.com/hieuvoq/erc20-check#mainnet-example-why-floki-received-notice)

### [chain-event-indexer](https://github.com/hieuvoq/chain-event-indexer) · What happens after a restart?

The indexer caught up on Sepolia, then replayed **191 events** and inserted **zero new rows**. All 669 event IDs in PostgreSQL matched an independent RPC read. [Reproduce the recovery test](https://github.com/hieuvoq/chain-event-indexer#recovery-demo).

### [rpc-watch-bot](https://github.com/hieuvoq/rpc-watch-bot) · What if both nodes get stuck at the same block?

Two RPCs can agree and still be stale. This Telegram bot tracks how long their shared block height stays unchanged and sends a recovery alert when both advance. [Try it locally](https://github.com/hieuvoq/rpc-watch-bot#try-it-locally).

## GitHub Wrapped · My work account [@hieuvq98](https://github.com/hieuvq98)

[![GitHub Wrapped for my work account @hieuvq98](https://git-wrapped.com/api/github/wrapped-card?username=hieuvq98&theme=0)](https://git-wrapped.com/profiles/hieuvq98)
